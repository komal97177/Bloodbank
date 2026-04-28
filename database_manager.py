import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import mysql.connector
from mysql.connector import Error
from datetime import datetime

class DatabaseManager:
    def __init__(self, root):
        self.root = root
        self.root.title("🩸 RedDot - Database Management System")
        self.root.geometry("1400x800")
        self.root.configure(bg='#FFF5F5')
        
        # Blood bank theme colors
        self.colors = {
            'primary': '#8B0000',
            'secondary': '#DC143C',
            'success': '#28a745',
            'danger': '#dc3545',
            'warning': '#ffc107',
            'info': '#17a2b8',
            'bg': '#FFF5F5',
            'white': '#FFFFFF',
            'dark': '#4A0000'
        }
        
        # Database connection parameters - UPDATE THESE
        self.db_config = {
            'host': 'localhost',
            'user': 'root',
            'password': 'IGDTUW@1000',  # ← PUT YOUR ACTUAL PASSWORD HERE
            'database': 'blood_bank'
        }
        
        # Test connection and setup
        if not self.test_connection():
            return
        
        # Setup UI
        self.create_menu()
        self.create_header()
        self.create_notebook()
        self.create_status_bar()
        
    def test_connection(self):
        """Test database connection"""
        try:
            # Test without database first
            test_config = self.db_config.copy()
            test_config.pop('database')
            conn = mysql.connector.connect(**test_config)
            conn.close()
            
            # Now test with database
            conn = mysql.connector.connect(**self.db_config)
            self.db_connection = conn
            self.cursor = conn.cursor()
            self.status_bar.config(text="✅ Connected to Blood Bank Database")
            return True
        except Error as e:
            messagebox.showerror("Connection Error", 
                f"Cannot connect to database:\n\n{str(e)}\n\n"
                "Please check:\n"
                "1. MySQL is running\n"
                "2. Password in db_config is correct\n"
                "3. Database 'blood_bank' exists")
            self.status_bar.config(text="❌ Database Connection Failed")
            return False
    
    def create_header(self):
        """Create header with blood bank theme"""
        header_frame = tk.Frame(self.root, bg='#8B0000', height=70)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title = tk.Label(header_frame, text="🩸 REDDOT DATABASE MANAGEMENT SYSTEM 🩸",
                        font=('Helvetica', 18, 'bold'), bg='#8B0000', fg='white')
        title.pack(expand=True)
        
        subtitle = tk.Label(header_frame, text="SQL Query Executor | Data Manager | Schema Viewer",
                           font=('Helvetica', 10), bg='#8B0000', fg='#FFB6C1')
        subtitle.pack()
    
    def create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Results", command=self.export_results)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_app)
        
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Execute SQL File", command=self.execute_sql_file)
        tools_menu.add_command(label="Clear Results", command=self.clear_results)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="SQL Reference", command=self.show_sql_reference)
        help_menu.add_command(label="About", command=self.show_about)
    
    def create_notebook(self):
        """Create tabbed interface"""
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: SQL Query Executor
        self.query_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.query_frame, text="📝 SQL Query Executor")
        self.setup_query_executor()
        
        # Tab 2: Table Viewer
        self.viewer_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.viewer_frame, text="👁️ Table Viewer")
        self.setup_table_viewer()
        
        # Tab 3: Database Schema
        self.schema_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.schema_frame, text="📊 Database Schema")
        self.setup_schema_viewer()
    
    def setup_query_executor(self):
        """Setup SQL query execution interface"""
        # Query input area
        input_frame = tk.LabelFrame(self.query_frame, text="SQL Query", 
                                    font=('Arial', 10, 'bold'))
        input_frame.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)
        
        self.query_text = scrolledtext.ScrolledText(input_frame, height=8, 
                                                     font=('Courier', 11))
        self.query_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Sample queries
        sample_frame = tk.Frame(input_frame)
        sample_frame.pack(fill=tk.X, padx=5, pady=5)
        
        samples = [
            ("SELECT * FROM donor", "SELECT * FROM donor"),
            ("SELECT * FROM blood_stock", "SELECT * FROM blood_stock"),
            ("Blood Stock", "SELECT blood_group, quantity FROM blood_stock"),
            ("Pending Requests", "SELECT * FROM request WHERE status = 'Pending'"),
        ]
        
        for text, query in samples:
            tk.Button(sample_frame, text=text, 
                     command=lambda q=query: self.insert_query(q),
                     bg='#3498db', fg='white', padx=10, pady=2).pack(side=tk.LEFT, padx=2)
        
        # Execute button
        btn_frame = tk.Frame(self.query_frame)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="▶ EXECUTE QUERY", command=self.execute_query,
                 bg='#8B0000', fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="🗑 CLEAR", command=self.clear_query,
                 bg='#f39c12', fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=10)
        
        # Results area
        results_frame = tk.LabelFrame(self.query_frame, text="Query Results",
                                      font=('Arial', 10, 'bold'))
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Treeview for results
        self.result_tree = ttk.Treeview(results_frame, show='headings')
        self.result_tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        # Scrollbars
        v_scroll = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.result_tree.yview)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.result_tree.configure(yscrollcommand=v_scroll.set)
        
        h_scroll = ttk.Scrollbar(results_frame, orient=tk.HORIZONTAL, command=self.result_tree.xview)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.result_tree.configure(xscrollcommand=h_scroll.set)
        
        # Status label
        self.query_status = tk.Label(self.query_frame, text="Ready", anchor='w',
                                     bg='#FFF5F5', fg='#8B0000')
        self.query_status.pack(fill=tk.X, padx=10, pady=5)
    
    def insert_query(self, query):
        """Insert sample query"""
        self.query_text.delete('1.0', tk.END)
        self.query_text.insert('1.0', query)
    
    def execute_query(self):
        """Execute SQL query and display results"""
        query = self.query_text.get('1.0', tk.END).strip()
        
        if not query:
            messagebox.showwarning("Empty Query", "Please enter a SQL query")
            return
        
        # Clear previous results
        for item in self.result_tree.get_children():
            self.result_tree.delete(item)
        
        try:
            # Reconnect if needed
            if not hasattr(self, 'db_connection') or not self.db_connection.is_connected():
                self.db_connection = mysql.connector.connect(**self.db_config)
                self.cursor = self.db_connection.cursor()
            
            # Execute query
            self.cursor.execute(query)
            
            # Check if query returns results
            if self.cursor.description:
                # SELECT query - fetch results
                results = self.cursor.fetchall()
                columns = [desc[0] for desc in self.cursor.description]
                
                # Configure treeview
                self.result_tree['columns'] = columns
                for col in columns:
                    self.result_tree.heading(col, text=col)
                    self.result_tree.column(col, width=150, anchor='center')
                
                # Insert data
                for row in results:
                    self.result_tree.insert('', tk.END, values=row)
                
                self.query_status.config(text=f"✅ Success: {len(results)} rows returned")
            else:
                # INSERT/UPDATE/DELETE query
                self.db_connection.commit()
                affected = self.cursor.rowcount
                self.query_status.config(text=f"✅ Query executed successfully. {affected} rows affected.")
                messagebox.showinfo("Success", f"Query executed!\n{affected} rows affected.")
                
        except Error as e:
            self.query_status.config(text=f"❌ Error: {str(e)}")
            messagebox.showerror("Query Error", str(e))
        except Exception as e:
            self.query_status.config(text=f"❌ Error: {str(e)}")
            messagebox.showerror("Error", str(e))
    
    def clear_query(self):
        """Clear query text area"""
        self.query_text.delete('1.0', tk.END)
        self.query_status.config(text="Ready")
    
    def clear_results(self):
        """Clear results treeview"""
        for item in self.result_tree.get_children():
            self.result_tree.delete(item)
        self.query_status.config(text="Results cleared")
    
    def setup_table_viewer(self):
        """Setup table viewer"""
        # Table selection
        select_frame = tk.Frame(self.viewer_frame, bg='#FFF5F5')
        select_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(select_frame, text="Select Table:", font=('Arial', 11, 'bold'),
                bg='#FFF5F5', fg='#8B0000').pack(side=tk.LEFT, padx=5)
        
        self.viewer_table_var = tk.StringVar()
        self.viewer_table_combo = ttk.Combobox(select_frame, textvariable=self.viewer_table_var,
                                                values=['donor', 'blood_stock', 'donation', 'hospital', 'request'],
                                                width=20)
        self.viewer_table_combo.pack(side=tk.LEFT, padx=5)
        self.viewer_table_combo.bind('<<ComboboxSelected>>', self.view_table_data)
        
        tk.Button(select_frame, text="Refresh", command=self.view_table_data,
                 bg='#3498db', fg='white', padx=15, pady=3, cursor='hand2').pack(side=tk.LEFT, padx=10)
        
        # Treeview for table data
        tree_frame = tk.Frame(self.viewer_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.viewer_tree = ttk.Treeview(tree_frame, show='headings')
        self.viewer_tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        v_scroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.viewer_tree.yview)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.viewer_tree.configure(yscrollcommand=v_scroll.set)
        
        h_scroll = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.viewer_tree.xview)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.viewer_tree.configure(xscrollcommand=h_scroll.set)
        
        self.viewer_status = tk.Label(self.viewer_frame, text="Select a table to view", 
                                      anchor='w', bg='#FFF5F5', fg='#8B0000')
        self.viewer_status.pack(fill=tk.X, padx=10, pady=5)
    
    def view_table_data(self, event=None):
        """View data from selected table"""
        table = self.viewer_table_var.get()
        if not table:
            return
        
        self.viewer_status.config(text=f"Loading {table}...")
        
        try:
            # Reconnect if needed
            if not hasattr(self, 'db_connection') or not self.db_connection.is_connected():
                self.db_connection = mysql.connector.connect(**self.db_config)
                self.cursor = self.db_connection.cursor()
            
            # Get data
            self.cursor.execute(f"SELECT * FROM {table} LIMIT 200")
            data = self.cursor.fetchall()
            columns = [desc[0] for desc in self.cursor.description]
            
            # Clear and configure tree
            for item in self.viewer_tree.get_children():
                self.viewer_tree.delete(item)
            
            self.viewer_tree['columns'] = columns
            for col in columns:
                self.viewer_tree.heading(col, text=col)
                self.viewer_tree.column(col, width=120, anchor='center')
            
            # Insert data
            for row in data:
                self.viewer_tree.insert('', tk.END, values=row)
            
            self.viewer_status.config(text=f"✅ {len(data)} records found in {table}")
            
        except Error as e:
            self.viewer_status.config(text=f"❌ Error: {str(e)}")
            messagebox.showerror("Error", str(e))
    
    def setup_schema_viewer(self):
        """Setup database schema viewer"""
        # Schema info text area
        self.schema_text = scrolledtext.ScrolledText(self.schema_frame, font=('Courier', 10))
        self.schema_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Load schema button
        btn_frame = tk.Frame(self.schema_frame)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Load Database Schema", command=self.load_schema,
                 bg='#8B0000', fg='white', font=('Arial', 11, 'bold'),
                 padx=20, pady=5, cursor='hand2').pack()
    
    def load_schema(self):
        """Load and display database schema"""
        self.schema_text.delete('1.0', tk.END)
        
        try:
            # Reconnect if needed
            if not hasattr(self, 'db_connection') or not self.db_connection.is_connected():
                self.db_connection = mysql.connector.connect(**self.db_config)
                self.cursor = self.db_connection.cursor()
            
            # Get all tables
            self.cursor.execute("SHOW TABLES")
            tables = self.cursor.fetchall()
            
            self.schema_text.insert(tk.END, "="*60 + "\n")
            self.schema_text.insert(tk.END, "📊 BLOOD BANK DATABASE SCHEMA\n")
            self.schema_text.insert(tk.END, "="*60 + "\n\n")
            
            for table in tables:
                table_name = table[0]
                self.schema_text.insert(tk.END, f"📋 TABLE: {table_name.upper()}\n")
                self.schema_text.insert(tk.END, "-"*40 + "\n")
                
                # Get table structure
                self.cursor.execute(f"DESCRIBE {table_name}")
                columns = self.cursor.fetchall()
                
                self.schema_text.insert(tk.END, f"{'Field':<20} {'Type':<15} {'Null':<8} {'Key':<8}\n")
                self.schema_text.insert(tk.END, "-"*60 + "\n")
                
                for col in columns:
                    field, type_, null, key, default, extra = col
                    self.schema_text.insert(tk.END, f"{field:<20} {type_:<15} {null:<8} {key:<8}\n")
                
                # Get row count
                self.cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
                count = self.cursor.fetchone()[0]
                
                self.schema_text.insert(tk.END, f"\n📊 Total Records: {count}\n")
                self.schema_text.insert(tk.END, "\n" + "="*60 + "\n\n")
            
            self.schema_text.insert(tk.END, "✅ Schema loaded successfully!\n")
            
        except Error as e:
            self.schema_text.insert(tk.END, f"❌ Error loading schema: {str(e)}\n")
            messagebox.showerror("Error", str(e))
    
    def execute_sql_file(self):
        """Execute SQL from file"""
        filename = filedialog.askopenfilename(filetypes=[("SQL files", "*.sql")])
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    queries = f.read()
                
                self.query_text.delete('1.0', tk.END)
                self.query_text.insert('1.0', queries)
                self.notebook.select(self.query_frame)
                messagebox.showinfo("Success", f"Loaded {filename}")
            except Exception as e:
                messagebox.showerror("Error", str(e))
    
    def export_results(self):
        """Export query results to CSV"""
        if not self.result_tree.get_children():
            messagebox.showwarning("No Results", "No results to export")
            return
        
        filename = filedialog.asksaveasfilename(defaultextension=".csv", 
                                                filetypes=[("CSV files", "*.csv")])
        
        if filename:
            try:
                import csv
                columns = self.result_tree['columns']
                
                with open(filename, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(columns)
                    
                    for item in self.result_tree.get_children():
                        values = self.result_tree.item(item)['values']
                        writer.writerow(values)
                
                messagebox.showinfo("Success", f"Exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", str(e))
    
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = tk.Label(self.root, text="Initializing...", bd=1, 
                                    relief=tk.SUNKEN, anchor='w', 
                                    bg='#FFF5F5', fg='#8B0000')
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def show_sql_reference(self):
        """Show SQL reference"""
        ref_window = tk.Toplevel(self.root)
        ref_window.title("SQL Reference")
        ref_window.geometry("700x500")
        ref_window.configure(bg='#FFF5F5')
        
        text = scrolledtext.ScrolledText(ref_window, font=('Courier', 10))
        text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        reference = """
📚 SQL REFERENCE GUIDE

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SELECT Queries:
━━━━━━━━━━━━━━━
SELECT * FROM donor;
SELECT name, blood_group FROM donor;
SELECT * FROM donor WHERE blood_group = 'O+';
SELECT * FROM donor WHERE age BETWEEN 18 AND 60;

INSERT Queries:
━━━━━━━━━━━━━━━
INSERT INTO donor (name, age, blood_group, contact) 
VALUES ('John Doe', 25, 'A+', '9876543210');

UPDATE Queries:
━━━━━━━━━━━━━━━
UPDATE donor SET age = 26 WHERE donor_id = 1;
UPDATE blood_stock SET quantity = quantity + 5 WHERE blood_group = 'O+';

DELETE Queries:
━━━━━━━━━━━━━━━
DELETE FROM donor WHERE donor_id = 5;
DELETE FROM request WHERE status = 'Completed';

JOIN Queries:
━━━━━━━━━━━━━
SELECT d.name, d.blood_group, dn.donation_date 
FROM donor d 
JOIN donation dn ON d.donor_id = dn.donor_id;

Aggregate Functions:
━━━━━━━━━━━━━━━━━━━━
SELECT COUNT(*) FROM donor;
SELECT blood_group, COUNT(*) FROM donor GROUP BY blood_group;
SELECT AVG(age) FROM donor;
SELECT SUM(quantity) FROM blood_stock;
"""
        text.insert('1.0', reference)
        text.config(state='disabled')
    
    def show_about(self):
        """Show about dialog"""
        about_text = """🩸 RedDot Database Management System
Version 2.0

A comprehensive tool for managing the Blood Bank Database.

Features:
• Execute SQL queries
• View table data
• Export results to CSV
• Database schema viewer

Developed by:
Komal Dagar (10001012024)
Micky Jha (11701012024)

IGDTUW - CSE Department
© 2024"""
        messagebox.showinfo("About", about_text)
    
    def exit_app(self):
        """Exit the application"""
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            if hasattr(self, 'db_connection') and self.db_connection.is_connected():
                self.cursor.close()
                self.db_connection.close()
            self.root.quit()
            self.root.destroy()

def main():
    root = tk.Tk()
    app = DatabaseManager(root)
    root.mainloop()

if __name__ == "__main__":
    main()