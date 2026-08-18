import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, abort

app = Flask(__name__)
# Secret key for session management and flash messages
app.secret_key = 'expense_tracker_intern_crowd_secret_key'

DATABASE = 'expenses.db'

# Predefined valid categories for the application
CATEGORIES = [
    'Food',
    'Travel',
    'Education',
    'Shopping',
    'Bills',
    'Entertainment',
    'Health',
    'Other'
]

def get_db_connection():
    """Establishes and returns a database connection with dict-like row access."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Automatically creates the expenses table if it does not exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL,
            notes TEXT
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

@app.route('/')
def index():
    """Home / Dashboard Page showing key metrics, recent expenses, and category summary."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 1. Total Expenses Count & Amount
    cursor.execute('SELECT COUNT(*), COALESCE(SUM(amount), 0) FROM expenses')
    total_count_row = cursor.fetchone()
    total_count = total_count_row[0]
    total_amount = total_count_row[1]
    
    # 2. Current Month's Total
    current_month_str = datetime.now().strftime('%Y-%m')
    cursor.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE date LIKE ?", 
        (f'{current_month_str}%',)
    )
    month_total = cursor.fetchone()[0]
    
    # 3. Active Categories Count
    cursor.execute('SELECT COUNT(DISTINCT category) FROM expenses')
    categories_used = cursor.fetchone()[0]
    
    # 4. Recent Expenses (Latest 5)
    cursor.execute('SELECT * FROM expenses ORDER BY date DESC, id DESC LIMIT 5')
    recent_expenses = cursor.fetchall()
    
    # 5. Category-wise Spending Breakdown Preview
    cursor.execute('''
        SELECT category, COUNT(*) as count, SUM(amount) as total 
        FROM expenses 
        GROUP BY category 
        ORDER BY total DESC
    ''')
    category_summary = cursor.fetchall()
    
    conn.close()
    
    return render_template(
        'index.html',
        total_count=total_count,
        total_amount=total_amount,
        month_total=month_total,
        categories_used=categories_used,
        recent_expenses=recent_expenses,
        category_summary=category_summary,
        current_month_name=datetime.now().strftime('%B %Y')
    )

@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    """Form to add a new expense with validation."""
    if request.method == 'POST':
        description = request.form.get('description', '').strip()
        category = request.form.get('category', '').strip()
        amount_str = request.form.get('amount', '').strip()
        date_str = request.form.get('date', '').strip()
        notes = request.form.get('notes', '').strip()
        
        # Validation checks
        errors = []
        if not description:
            errors.append('Expense name/description is required.')
        if not category or category not in CATEGORIES:
            errors.append('Please select a valid category.')
        
        try:
            amount = float(amount_str)
            if amount <= 0:
                errors.append('Amount must be a positive number greater than 0.')
        except (ValueError, TypeError):
            errors.append('Please enter a valid numerical amount.')
            amount = 0.0
            
        if not date_str:
            errors.append('Expense date is required.')
            
        if errors:
            for err in errors:
                flash(err, 'danger')
            return render_template(
                'add_expense.html',
                categories=CATEGORIES,
                form_data=request.form
            )
            
        # Save to Database using parameterized query
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO expenses (description, category, amount, date, notes) VALUES (?, ?, ?, ?, ?)',
            (description, category, amount, date_str, notes)
        )
        conn.commit()
        conn.close()
        
        flash('Expense added successfully!', 'success')
        return redirect(url_for('view_expenses'))
        
    today_date = datetime.now().strftime('%Y-%m-%d')
    return render_template('add_expense.html', categories=CATEGORIES, today_date=today_date, form_data={})

@app.route('/expenses')
def view_expenses():
    """View all expenses table with search, category filtering, and sorting."""
    search_query = request.args.get('search', '').strip()
    selected_category = request.args.get('category', '').strip()
    sort_by = request.args.get('sort', 'newest').strip()
    
    conn = get_db_connection()
    
    # Build dynamic SQL query
    query = 'SELECT * FROM expenses WHERE 1=1'
    params = []
    
    if search_query:
        query += ' AND (description LIKE ? OR notes LIKE ?)'
        params.extend([f'%{search_query}%', f'%{search_query}%'])
        
    if selected_category and selected_category != 'All':
        query += ' AND category = ?'
        params.append(selected_category)
        
    if sort_by == 'oldest':
        query += ' ORDER BY date ASC, id ASC'
    elif sort_by == 'highest':
        query += ' ORDER BY amount DESC, id DESC'
    elif sort_by == 'lowest':
        query += ' ORDER BY amount ASC, id ASC'
    else:  # 'newest' default
        query += ' ORDER BY date DESC, id DESC'
        
    cursor = conn.cursor()
    cursor.execute(query, params)
    expenses = cursor.fetchall()
    
    # Calculate summary total for the filtered result set
    total_filtered_amount = sum(e['amount'] for e in expenses)
    
    conn.close()
    
    return render_template(
        'expenses.html',
        expenses=expenses,
        categories=CATEGORIES,
        search_query=search_query,
        selected_category=selected_category,
        sort_by=sort_by,
        total_filtered_amount=total_filtered_amount
    )

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_expense(id):
    """Form to edit/update an existing expense."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM expenses WHERE id = ?', (id,))
    expense = cursor.fetchone()
    
    if expense is None:
        conn.close()
        flash('Expense not found.', 'danger')
        return redirect(url_for('view_expenses'))
        
    if request.method == 'POST':
        description = request.form.get('description', '').strip()
        category = request.form.get('category', '').strip()
        amount_str = request.form.get('amount', '').strip()
        date_str = request.form.get('date', '').strip()
        notes = request.form.get('notes', '').strip()
        
        errors = []
        if not description:
            errors.append('Expense name/description is required.')
        if not category or category not in CATEGORIES:
            errors.append('Please select a valid category.')
            
        try:
            amount = float(amount_str)
            if amount <= 0:
                errors.append('Amount must be a positive number greater than 0.')
        except (ValueError, TypeError):
            errors.append('Please enter a valid numerical amount.')
            amount = 0.0
            
        if not date_str:
            errors.append('Expense date is required.')
            
        if errors:
            for err in errors:
                flash(err, 'danger')
            conn.close()
            return render_template('edit_expense.html', expense=expense, categories=CATEGORIES)
            
        cursor.execute(
            '''UPDATE expenses 
               SET description = ?, category = ?, amount = ?, date = ?, notes = ? 
               WHERE id = ?''',
            (description, category, amount, date_str, notes, id)
        )
        conn.commit()
        conn.close()
        
        flash('Expense updated successfully!', 'success')
        return redirect(url_for('view_expenses'))
        
    conn.close()
    return render_template('edit_expense.html', expense=expense, categories=CATEGORIES)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_expense(id):
    """Deletes an expense record via POST method."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM expenses WHERE id = ?', (id,))
    expense = cursor.fetchone()
    
    if expense is None:
        conn.close()
        flash('Expense not found.', 'danger')
        return redirect(url_for('view_expenses'))
        
    cursor.execute('DELETE FROM expenses WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    flash('Expense deleted successfully!', 'success')
    return redirect(url_for('view_expenses'))

@app.route('/categories')
def category_summary():
    """Category-wise spending analysis with counts, totals, percentages, and Chart data."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Total overall amount for percentage calculation
    cursor.execute('SELECT COALESCE(SUM(amount), 0) FROM expenses')
    overall_total = cursor.fetchone()[0]
    
    # Category aggregation query
    cursor.execute('''
        SELECT category, COUNT(*) as count, SUM(amount) as total 
        FROM expenses 
        GROUP BY category 
        ORDER BY total DESC
    ''')
    raw_summary = cursor.fetchall()
    conn.close()
    
    summary_data = []
    chart_labels = []
    chart_values = []
    
    for row in raw_summary:
        cat = row['category']
        cnt = row['count']
        tot = row['total']
        pct = (tot / overall_total * 100) if overall_total > 0 else 0
        summary_data.append({
            'category': cat,
            'count': cnt,
            'total': tot,
            'percentage': round(pct, 1)
        })
        chart_labels.append(cat)
        chart_values.append(round(tot, 2))
        
    return render_template(
        'category_summary.html',
        summary_data=summary_data,
        overall_total=overall_total,
        chart_labels=chart_labels,
        chart_values=chart_values
    )

@app.errorhandler(404)
def page_not_found(e):
    return render_template('base.html', content="<div class='card text-center my-5'><h2>404 - Page Not Found</h2><p>The page you are looking for does not exist.</p><a href='/' class='btn btn-primary'>Go to Dashboard</a></div>"), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('base.html', content="<div class='card text-center my-5'><h2>500 - Internal Server Error</h2><p>An unexpected error occurred. Please try again.</p><a href='/' class='btn btn-primary'>Go to Dashboard</a></div>"), 500

if __name__ == '__main__':
    # Run the application locally on localhost (127.0.0.1:5000)
    print("Starting Expense Tracker server on http://127.0.0.1:5000/")
    app.run(host='127.0.0.1', port=5000, debug=True)
