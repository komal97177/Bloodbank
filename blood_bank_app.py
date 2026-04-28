import tkinter as tk
from tkinter import ttk, messagebox, font
from db_config import DatabaseConnection
from datetime import datetime

class BloodBankSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("🩸 RedDot - Blood Bank Management System")
        self.root.geometry("1300x750")
        
        # Blood Bank Theme Colors
        self.colors = {
            'primary': '#8B0000',      # Dark Red
            'secondary': '#DC143C',     # Crimson  
            'accent': '#FF6B6B',        # Light Red
            'success': '#28a745',       # Green
            'danger': '#dc3545',        # Red
            'warning': '#ffc107',       # Yellow
            'info': '#17a2b8',          # Info Blue
            'bg': '#FFF5F5',            # Very Light Red/White
            'white': '#FFFFFF',
            'dark': '#4A0000',          # Very Dark Red
            'blood_drop': '#C41E3A',    # Blood Red
            'header_bg': '#660000',     # Dark Red Header
            'card_bg': '#FFFFFF'
        }
        
        self.root.configure(bg=self.colors['bg'])
        
        # Database connection
        self.db = DatabaseConnection()
        
        # Current user role
        self.current_role = "admin"
        
        # Setup UI
        self.setup_styles()
        self.create_header()
        self.create_menu_bar()
        self.create_main_frame()
        self.show_home_page()
        
    def setup_styles(self):
        """Configure custom styles for blood bank theme"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Button styles
        style.configure('Blood.TButton', background=self.colors['primary'], 
                       foreground='white', font=('Arial', 10, 'bold'),
                       padding=10)
        style.map('Blood.TButton',
                 background=[('active', self.colors['secondary'])])
        
        # Success button
        style.configure('Success.TButton', background=self.colors['success'],
                       foreground='white', font=('Arial', 10, 'bold'))
        
        # Card frame style
        style.configure('Card.TFrame', background=self.colors['white'],
                       relief='raised', borderwidth=1)
        
        # Configure custom fonts
        self.title_font = font.Font(family='Helvetica', size=18, weight='bold')
        self.heading_font = font.Font(family='Helvetica', size=12, weight='bold')
        self.normal_font = font.Font(family='Helvetica', size=10)
        
    def create_header(self):
        """Create blood bank themed header"""
        header_frame = tk.Frame(self.root, bg=self.colors['header_bg'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        # Blood drop icon and title
        title_label = tk.Label(header_frame, 
                              text="🩸 REDDOT BLOOD BANK MANAGEMENT SYSTEM 🩸", 
                              font=('Helvetica', 20, 'bold'), 
                              bg=self.colors['header_bg'], 
                              fg='white')
        title_label.pack(expand=True)
        
        # Subtitle
        subtitle = tk.Label(header_frame, 
                           text="Saving Lives Through Efficient Blood Management",
                           font=('Helvetica', 10), 
                           bg=self.colors['header_bg'], 
                           fg='#FFB6C1')
        subtitle.pack()
        
    def create_menu_bar(self):
        """Create menu bar with blood bank theme"""
        menubar = tk.Menu(self.root, bg=self.colors['primary'], fg='white')
        self.root.config(menu=menubar)
        
        # File Menu
        file_menu = tk.Menu(menubar, tearoff=0, bg=self.colors['white'])
        menubar.add_cascade(label="📁 File", menu=file_menu)
        file_menu.add_command(label="🏠 Home", command=self.show_home_page)
        file_menu.add_separator()
        file_menu.add_command(label="🚪 Exit", command=self.exit_app)
        
        # View Menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="👁️ View", menu=view_menu)
        view_menu.add_command(label="📋 All Donors", command=self.show_all_donors)
        view_menu.add_command(label="💉 Blood Stock", command=self.show_blood_stock)
        view_menu.add_command(label="📊 Requests", command=self.show_requests)
        
        # Reports Menu
        reports_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📈 Reports", menu=reports_menu)
        reports_menu.add_command(label="Donation Summary", command=self.show_donation_summary)
        reports_menu.add_command(label="Request Statistics", command=self.show_request_stats)
        
        # Help Menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="❓ Help", menu=help_menu)
        help_menu.add_command(label="📖 User Guide", command=self.show_user_guide)
        help_menu.add_command(label="ℹ️ About", command=self.show_about)
        
    def create_main_frame(self):
        """Create main frame for content display"""
        self.main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
    def clear_main_frame(self):
        """Clear all widgets from main frame"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
    def create_stat_card(self, parent, title, value, column, icon="📊"):
        """Create a statistics card with theme"""
        card = tk.Frame(parent, bg=self.colors['card_bg'], relief=tk.RAISED, bd=1, 
                       highlightbackground=self.colors['primary'], highlightthickness=2)
        card.grid(row=0, column=column, padx=15, pady=10, ipadx=30, ipady=15, sticky='nsew')
        
        # Icon and title
        title_label = tk.Label(card, text=f"{icon} {title}", 
                              font=self.heading_font, bg=self.colors['card_bg'], 
                              fg=self.colors['dark'])
        title_label.pack()
        
        # Value
        value_label = tk.Label(card, text=str(value), 
                              font=('Helvetica', 28, 'bold'), 
                              bg=self.colors['card_bg'], 
                              fg=self.colors['primary'])
        value_label.pack(pady=10)
        
        # Decorative line
        line = tk.Frame(card, bg=self.colors['primary'], height=2)
        line.pack(fill=tk.X, padx=20, pady=5)
        
        return card
        
    def show_home_page(self):
        """Display the home page with statistics"""
        self.clear_main_frame()
        
        # Welcome message
        welcome_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        welcome_frame.pack(fill=tk.X, pady=(0, 20))
        
        welcome_label = tk.Label(welcome_frame, 
                                text="🏥 Welcome to RedDot Blood Bank Management System",
                                font=('Helvetica', 16, 'bold'),
                                bg=self.colors['bg'],
                                fg=self.colors['primary'])
        welcome_label.pack()
        
        # Get statistics from database
        try:
            total_donors = self.db.fetch_one("SELECT COUNT(*) FROM donor")
            total_donors = total_donors[0] if total_donors else 0
            
            total_blood = self.db.fetch_one("SELECT SUM(quantity) FROM blood_stock")
            total_blood = total_blood[0] if total_blood and total_blood[0] else 0
            
            pending_requests = self.db.fetch_one("SELECT COUNT(*) FROM request WHERE status = 'Pending'")
            pending_requests = pending_requests[0] if pending_requests else 0
            
            completed_requests = self.db.fetch_one("SELECT COUNT(*) FROM request WHERE status = 'Completed'")
            completed_requests = completed_requests[0] if completed_requests else 0
            
            total_hospitals = self.db.fetch_one("SELECT COUNT(*) FROM hospital")
            total_hospitals = total_hospitals[0] if total_hospitals else 0
        except:
            total_donors = 0
            total_blood = 0
            pending_requests = 0
            completed_requests = 0
            total_hospitals = 0
        
        # Stats cards row 1
        stats_frame1 = tk.Frame(self.main_frame, bg=self.colors['bg'])
        stats_frame1.pack(fill=tk.X, pady=10)
        
        # Configure grid columns to be equal width
        for i in range(3):
            stats_frame1.columnconfigure(i, weight=1)
        
        self.create_stat_card(stats_frame1, "Total Donors", total_donors, 0, "👥")
        self.create_stat_card(stats_frame1, "Blood Units Available", f"{total_blood} units", 1, "💉")
        self.create_stat_card(stats_frame1, "Pending Requests", pending_requests, 2, "⏳")
        
        # Stats cards row 2
        stats_frame2 = tk.Frame(self.main_frame, bg=self.colors['bg'])
        stats_frame2.pack(fill=tk.X, pady=10)
        
        for i in range(3):
            stats_frame2.columnconfigure(i, weight=1)
        
        self.create_stat_card(stats_frame2, "Completed Requests", completed_requests, 0, "✅")
        self.create_stat_card(stats_frame2, "Partner Hospitals", total_hospitals, 1, "🏥")
        
        # Quick Actions Section
        actions_frame = tk.LabelFrame(self.main_frame, text="⚡ Quick Actions", 
                                     font=self.heading_font,
                                     bg=self.colors['white'],
                                     fg=self.colors['primary'],
                                     padx=10, pady=10)
        actions_frame.pack(fill=tk.X, pady=20)
        
        button_config = {
            'font': self.heading_font,
            'width': 22,
            'height': 2,
            'bg': self.colors['primary'],
            'fg': 'white',
            'activebackground': self.colors['secondary'],
            'activeforeground': 'white',
            'relief': tk.RAISED,
            'cursor': 'hand2'
        }
        
        # Row 1 of buttons
        btn_frame1 = tk.Frame(actions_frame, bg=self.colors['white'])
        btn_frame1.pack(pady=10)
        
        tk.Button(btn_frame1, text="➕ Register New Donor", 
                 command=self.show_donor_registration, **button_config).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame1, text="🔍 Search Blood", 
                 command=self.show_search_interface, **button_config).pack(side=tk.LEFT, padx=10)
        
        # Row 2 of buttons
        btn_frame2 = tk.Frame(actions_frame, bg=self.colors['white'])
        btn_frame2.pack(pady=10)
        
        tk.Button(btn_frame2, text="📋 View All Donors", 
                 command=self.show_all_donors, **button_config).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame2, text="🏥 Create Blood Request", 
                 command=self.show_request_form, **button_config).pack(side=tk.LEFT, padx=10)
        
        # Recent Activity Section
        recent_frame = tk.LabelFrame(self.main_frame, text="📋 Recent Donors",
                                    font=self.heading_font,
                                    bg=self.colors['white'],
                                    fg=self.colors['primary'])
        recent_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Get recent donors
        try:
            recent_donors = self.db.fetch_all("SELECT donor_id, name, blood_group, contact FROM donor ORDER BY donor_id DESC LIMIT 5")
            
            if recent_donors:
                # Create treeview for recent donors
                columns = ('ID', 'Name', 'Blood Group', 'Contact')
                tree = ttk.Treeview(recent_frame, columns=columns, show='headings', height=5)
                
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=200, anchor='center')
                
                for donor in recent_donors:
                    tree.insert('', tk.END, values=donor)
                
                tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            else:
                tk.Label(recent_frame, text="No donors registered yet", 
                        font=self.normal_font, bg=self.colors['white'],
                        fg=self.colors['dark']).pack(pady=20)
        except Exception as e:
            tk.Label(recent_frame, text=f"Error loading data: {str(e)}", 
                    font=self.normal_font, bg=self.colors['white'],
                    fg=self.colors['danger']).pack(pady=20)
    
    def show_donor_registration(self):
        """Show donor registration form"""
        self.clear_main_frame()
        
        # Form title with blood theme
        title_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=50)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="🩸 Donor Registration Form", 
                font=self.title_font, bg=self.colors['primary'], 
                fg='white').pack(expand=True)
        
        # Form frame
        form_frame = tk.Frame(self.main_frame, bg=self.colors['white'], 
                              relief=tk.RAISED, bd=2)
        form_frame.pack(pady=20, padx=100, fill=tk.BOTH, expand=True)
        
        # Form fields with better layout
        fields = [
            ("👤 Full Name:", "entry_name"),
            ("🎂 Age:", "entry_age"),
            ("🩸 Blood Group:", "combo_blood"),
            ("📞 Contact Number:", "entry_contact")
        ]
        
        self.form_entries = {}
        
        for i, (label_text, field_name) in enumerate(fields):
            row_frame = tk.Frame(form_frame, bg=self.colors['white'])
            row_frame.pack(fill=tk.X, padx=20, pady=10)
            
            label = tk.Label(row_frame, text=label_text, font=self.heading_font, 
                           bg=self.colors['white'], anchor='w', width=20)
            label.pack(side=tk.LEFT, padx=10)
            
            if field_name == "combo_blood":
                entry = ttk.Combobox(row_frame, values=['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'], 
                                    font=self.normal_font, width=30)
                entry.set('Select Blood Group')
            else:
                entry = tk.Entry(row_frame, font=self.normal_font, width=32, relief=tk.SUNKEN, bd=1)
            
            entry.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
            self.form_entries[field_name] = entry
        
        # Button frame
        button_frame = tk.Frame(form_frame, bg=self.colors['white'])
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="💾 Register Donor", command=self.save_donor,
                bg=self.colors['success'], fg='white', font=self.heading_font,
                padx=30, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=10)
        
        tk.Button(button_frame, text="↩️ Back to Home", command=self.show_home_page,
                bg=self.colors['danger'], fg='white', font=self.normal_font,
                padx=20, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=10)
    
    def save_donor(self):
        """Save donor information to database"""
        name = self.form_entries['entry_name'].get()
        age = self.form_entries['entry_age'].get()
        blood_group = self.form_entries['combo_blood'].get()
        contact = self.form_entries['entry_contact'].get()
        
        # Validation
        if not all([name, age, blood_group, contact]):
            messagebox.showwarning("⚠️ Incomplete Data", "Please fill all fields")
            return
        
        if blood_group == 'Select Blood Group':
            messagebox.showwarning("⚠️ Invalid Selection", "Please select a valid blood group")
            return
        
        if not age.isdigit() or int(age) < 16 or int(age) > 80:
            messagebox.showwarning("⚠️ Invalid Age", "Age must be between 16 and 80 years")
            return
        
        # Insert into database
        query = "INSERT INTO donor (name, age, blood_group, contact) VALUES (%s, %s, %s, %s)"
        cursor = self.db.execute_query(query, (name, age, blood_group, contact))
        
        if cursor:
            donor_id = cursor.lastrowid
            
            # Add to blood stock
            check_stock = self.db.fetch_one("SELECT stock_id, quantity FROM blood_stock WHERE blood_group = %s", (blood_group,))
            
            if check_stock:
                self.db.execute_query("UPDATE blood_stock SET quantity = quantity + 1 WHERE blood_group = %s", (blood_group,))
            else:
                self.db.execute_query("INSERT INTO blood_stock (blood_group, quantity) VALUES (%s, %s)", (blood_group, 1))
            
            # Record donation
            donation_date = datetime.now().strftime('%Y-%m-%d')
            self.db.execute_query("INSERT INTO donation (donor_id, blood_group, donation_date, quantity) VALUES (%s, %s, %s, %s)",
                                 (donor_id, blood_group, donation_date, 1))
            
            messagebox.showinfo("✅ Success", f"Donor {name} registered successfully!\nDonor ID: {donor_id}")
            self.show_home_page()
        else:
            messagebox.showerror("❌ Error", "Failed to register donor")
    
    def show_search_interface(self):
        """Show blood search interface with results display"""
        self.clear_main_frame()
        
        # Title
        title_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=50)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="🔍 Search Blood Availability", 
                font=self.title_font, bg=self.colors['primary'], 
                fg='white').pack(expand=True)
        
        # Search frame
        search_frame = tk.Frame(self.main_frame, bg=self.colors['white'], relief=tk.RAISED, bd=2)
        search_frame.pack(pady=20, padx=100, fill=tk.X)
        
        tk.Label(search_frame, text="Select Blood Group:", font=self.heading_font, 
                bg=self.colors['white'], fg=self.colors['dark']).pack(pady=15)
        
        self.search_blood_combo = ttk.Combobox(search_frame, values=['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'],
                                              font=self.normal_font, width=30)
        self.search_blood_combo.pack(pady=10)
        
        tk.Button(search_frame, text="🔍 Search Now", command=self.search_blood,
                bg=self.colors['primary'], fg='white', font=self.heading_font,
                padx=30, pady=8, cursor='hand2').pack(pady=15)
        
        # Results frame (this will show the search results)
        self.results_frame = tk.LabelFrame(self.main_frame, text="📊 Search Results",
                                          font=self.heading_font,
                                          bg=self.colors['white'],
                                          fg=self.colors['primary'])
        self.results_frame.pack(fill=tk.BOTH, expand=True, pady=20, padx=20)
        
        # Back button
        tk.Button(self.main_frame, text="↩️ Back to Home", command=self.show_home_page,
                 bg=self.colors['danger'], fg='white', font=self.normal_font,
                 padx=20, pady=5, cursor='hand2').pack(pady=10)
    
    def search_blood(self):
        """Search for blood donors by blood group and display results"""
        blood_group = self.search_blood_combo.get()
        
        if not blood_group:
            messagebox.showwarning("⚠️ No Selection", "Please select a blood group to search")
            return
        
        # Clear previous results
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        try:
            # Get blood stock info
            stock = self.db.fetch_one("SELECT quantity FROM blood_stock WHERE blood_group = %s", (blood_group,))
            stock_quantity = stock[0] if stock and stock[0] else 0
            
            # Show stock availability with color coding
            stock_frame = tk.Frame(self.results_frame, bg=self.colors['white'])
            stock_frame.pack(fill=tk.X, padx=10, pady=10)
            
            stock_text = f"💉 Available Stock for {blood_group}: {stock_quantity} units"
            stock_color = self.colors['success'] if stock_quantity > 5 else (self.colors['warning'] if stock_quantity > 0 else self.colors['danger'])
            
            stock_label = tk.Label(stock_frame, text=stock_text, 
                                  font=('Helvetica', 14, 'bold'), 
                                  bg=self.colors['white'], 
                                  fg=stock_color)
            stock_label.pack(pady=10)
            
            # Get donors with this blood group
            donors = self.db.fetch_all("SELECT donor_id, name, age, contact FROM donor WHERE blood_group = %s ORDER BY donor_id DESC", (blood_group,))
            
            if donors:
                # Create results label
                result_count = tk.Label(self.results_frame, 
                                       text=f"✅ Found {len(donors)} donor(s) with blood group {blood_group}",
                                       font=self.normal_font,
                                       bg=self.colors['white'],
                                       fg=self.colors['success'])
                result_count.pack(pady=5)
                
                # Create treeview for results
                columns = ('ID', 'Name', 'Age', 'Contact')
                tree = ttk.Treeview(self.results_frame, columns=columns, show='headings', height=10)
                
                # Configure columns
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=150, anchor='center')
                
                # Add data
                for donor in donors:
                    tree.insert('', tk.END, values=donor)
                
                tree.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
                
                # Add scrollbar
                scrollbar = ttk.Scrollbar(self.results_frame, orient=tk.VERTICAL, command=tree.yview)
                scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
                tree.configure(yscrollcommand=scrollbar.set)
                
                # Add export button
                export_btn = tk.Button(self.results_frame, text="📥 Export Results", 
                                      command=lambda: self.export_search_results(donors, blood_group),
                                      bg=self.colors['info'], fg='white',
                                      font=self.normal_font, padx=15, pady=5,
                                      cursor='hand2')
                export_btn.pack(pady=10)
                
            else:
                # No donors found
                no_results_frame = tk.Frame(self.results_frame, bg=self.colors['white'])
                no_results_frame.pack(expand=True, fill=tk.BOTH, pady=50)
                
                tk.Label(no_results_frame, text="🩸", font=('Arial', 48),
                        bg=self.colors['white']).pack()
                
                tk.Label(no_results_frame, text=f"No donors found for blood group {blood_group}",
                        font=self.heading_font, bg=self.colors['white'],
                        fg=self.colors['danger']).pack(pady=10)
                
                tk.Label(no_results_frame, text="Please register new donors or try another blood group",
                        font=self.normal_font, bg=self.colors['white'],
                        fg=self.colors['dark']).pack()
                
        except Exception as e:
            error_label = tk.Label(self.results_frame, text=f"❌ Error searching: {str(e)}",
                                  font=self.normal_font, bg=self.colors['white'],
                                  fg=self.colors['danger'])
            error_label.pack(pady=20)
    
    def export_search_results(self, donors, blood_group):
        """Export search results to CSV"""
        from tkinter import filedialog
        import csv
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile=f"blood_group_{blood_group}_donors.csv"
        )
        
        if filename:
            try:
                with open(filename, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(['Donor ID', 'Name', 'Age', 'Contact', 'Blood Group'])
                    for donor in donors:
                        writer.writerow([donor[0], donor[1], donor[2], donor[3], blood_group])
                
                messagebox.showinfo("✅ Success", f"Results exported to {filename}")
            except Exception as e:
                messagebox.showerror("❌ Error", f"Failed to export: {str(e)}")
    
    def show_all_donors(self):
        """Display all donors in the system"""
        self.clear_main_frame()
        
        # Title
        title_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=50)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="📋 All Registered Donors", 
                font=self.title_font, bg=self.colors['primary'], 
                fg='white').pack(expand=True)
        
        # Get all donors
        try:
            donors = self.db.fetch_all("SELECT donor_id, name, age, blood_group, contact FROM donor ORDER BY donor_id DESC")
            
            if donors:
                # Create frame for treeview
                tree_frame = tk.Frame(self.main_frame, bg=self.colors['white'])
                tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
                
                # Create treeview
                columns = ('ID', 'Name', 'Age', 'Blood Group', 'Contact')
                tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
                
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=150, anchor='center')
                
                # Add data with color coding for blood groups
                blood_colors = {
                    'A+': '#2ecc71', 'A-': '#27ae60',
                    'B+': '#3498db', 'B-': '#2980b9',
                    'AB+': '#9b59b6', 'AB-': '#8e44ad',
                    'O+': '#e74c3c', 'O-': '#c0392b'
                }
                
                for donor in donors:
                    item = tree.insert('', tk.END, values=donor)
                    # Color code blood group
                    bg_color = blood_colors.get(donor[3], self.colors['dark'])
                    tree.tag_configure(donor[3], foreground=bg_color, font=('Arial', 10, 'bold'))
                    tree.item(item, tags=(donor[3],))
                
                tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
                
                # Add scrollbar
                scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
                scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
                tree.configure(yscrollcommand=scrollbar.set)
                
                # Stats label
                stats_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
                stats_frame.pack(pady=10)
                
                tk.Label(stats_frame, text=f"👥 Total Donors: {len(donors)}", 
                        font=self.heading_font, bg=self.colors['bg'],
                        fg=self.colors['primary']).pack()
            else:
                # No donors message
                no_data_frame = tk.Frame(self.main_frame, bg=self.colors['white'])
                no_data_frame.pack(expand=True, fill=tk.BOTH, pady=100)
                
                tk.Label(no_data_frame, text="🩸", font=('Arial', 48),
                        bg=self.colors['white']).pack()
                tk.Label(no_data_frame, text="No donors registered yet",
                        font=self.heading_font, bg=self.colors['white'],
                        fg=self.colors['danger']).pack(pady=10)
                tk.Label(no_data_frame, text="Click 'Register New Donor' to add your first donor",
                        font=self.normal_font, bg=self.colors['white'],
                        fg=self.colors['dark']).pack()
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load donors: {str(e)}")
        
        # Back button
        tk.Button(self.main_frame, text="↩️ Back to Home", command=self.show_home_page,
                 bg=self.colors['danger'], fg='white', font=self.normal_font,
                 padx=20, pady=5, cursor='hand2').pack(pady=10)
    
    def show_blood_stock(self):
        """Display blood stock levels"""
        self.clear_main_frame()
        
        # Title
        title_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=50)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="💉 Blood Stock Inventory", 
                font=self.title_font, bg=self.colors['primary'], 
                fg='white').pack(expand=True)
        
        # Get blood stock
        try:
            stock = self.db.fetch_all("SELECT blood_group, quantity FROM blood_stock ORDER BY FIELD(blood_group, 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-')")
            
            if stock:
                # Create frame for stock display
                stock_frame = tk.Frame(self.main_frame, bg=self.colors['white'], relief=tk.RAISED, bd=2)
                stock_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
                
                # Header
                header_frame = tk.Frame(stock_frame, bg=self.colors['primary'])
                header_frame.pack(fill=tk.X)
                
                tk.Label(header_frame, text="🩸 Blood Group", font=self.heading_font, 
                        bg=self.colors['primary'], fg='white', width=20, height=2).pack(side=tk.LEFT, expand=True, fill=tk.X)
                tk.Label(header_frame, text="📦 Available Units", font=self.heading_font,
                        bg=self.colors['primary'], fg='white', width=20, height=2).pack(side=tk.LEFT, expand=True, fill=tk.X)
                
                # Add stock data with progress bars
                for blood_group, quantity in stock:
                    row_frame = tk.Frame(stock_frame, bg=self.colors['white'])
                    row_frame.pack(fill=tk.X, pady=5, padx=10)
                    
                    # Blood group label with color
                    bg_color = '#2ecc71' if quantity > 10 else '#f39c12' if quantity > 0 else '#e74c3c'
                    blood_label = tk.Label(row_frame, text=blood_group, font=('Arial', 14, 'bold'),
                                          bg=self.colors['white'], fg=bg_color, width=20)
                    blood_label.pack(side=tk.LEFT, expand=True, fill=tk.X)
                    
                    # Quantity and visual bar
                    qty_frame = tk.Frame(row_frame, bg=self.colors['white'])
                    qty_frame.pack(side=tk.LEFT, expand=True, fill=tk.X)
                    
                    qty_label = tk.Label(qty_frame, text=str(quantity), font=('Arial', 12),
                                        bg=self.colors['white'], width=10, anchor='w')
                    qty_label.pack(side=tk.LEFT)
                    
                    # Progress bar style
                    bar_length = min(200, quantity * 10)
                    if quantity > 0:
                        bar_color = '#27ae60' if quantity > 10 else '#f39c12'
                        bar = tk.Frame(qty_frame, bg=bar_color, height=20, width=bar_length)
                        bar.pack(side=tk.LEFT, padx=10)
                        
                        if quantity < 5:
                            warning = tk.Label(qty_frame, text="⚠️ Low Stock", font=('Arial', 8),
                                              bg=self.colors['white'], fg='red')
                            warning.pack(side=tk.LEFT, padx=5)
            else:
                no_data_frame = tk.Frame(self.main_frame, bg=self.colors['white'])
                no_data_frame.pack(expand=True, fill=tk.BOTH, pady=100)
                
                tk.Label(no_data_frame, text="💉", font=('Arial', 48),
                        bg=self.colors['white']).pack()
                tk.Label(no_data_frame, text="No blood stock records found",
                        font=self.heading_font, bg=self.colors['white'],
                        fg=self.colors['danger']).pack(pady=10)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load blood stock: {str(e)}")
        
        # Back button
        tk.Button(self.main_frame, text="↩️ Back to Home", command=self.show_home_page,
                 bg=self.colors['danger'], fg='white', font=self.normal_font,
                 padx=20, pady=5, cursor='hand2').pack(pady=10)
    
    def show_requests(self):
        """Display all blood requests"""
        self.clear_main_frame()
        
        # Title
        title_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=50)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="📊 Blood Requests Management", 
                font=self.title_font, bg=self.colors['primary'], 
                fg='white').pack(expand=True)
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self.main_frame)
        notebook.pack(fill=tk.BOTH, expand=True, pady=10, padx=20)
        
        # Pending requests tab
        pending_frame = tk.Frame(notebook, bg=self.colors['white'])
        notebook.add(pending_frame, text="⏳ Pending Requests")
        self.show_requests_by_status(pending_frame, 'Pending')
        
        # Approved requests tab
        approved_frame = tk.Frame(notebook, bg=self.colors['white'])
        notebook.add(approved_frame, text="✅ Approved Requests")
        self.show_requests_by_status(approved_frame, 'Approved')
        
        # Completed requests tab
        completed_frame = tk.Frame(notebook, bg=self.colors['white'])
        notebook.add(completed_frame, text="✔️ Completed Requests")
        self.show_requests_by_status(completed_frame, 'Completed')
        
        # Back button
        tk.Button(self.main_frame, text="↩️ Back to Home", command=self.show_home_page,
                 bg=self.colors['danger'], fg='white', font=self.normal_font,
                 padx=20, pady=5, cursor='hand2').pack(pady=10)
    
    def show_requests_by_status(self, parent, status):
        """Show requests filtered by status"""
        try:
            requests = self.db.fetch_all("""
                SELECT r.request_id, h.name, r.blood_group, r.quantity, r.request_date 
                FROM request r
                JOIN hospital h ON r.hospital_id = h.hospital_id
                WHERE r.status = %s
                ORDER BY r.request_date DESC
            """, (status,))
            
            if requests:
                columns = ('Request ID', 'Hospital', 'Blood Group', 'Quantity', 'Date')
                tree = ttk.Treeview(parent, columns=columns, show='headings', height=10)
                
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=180, anchor='center')
                
                for req in requests:
                    tree.insert('', tk.END, values=req)
                
                tree.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
                
                scrollbar = ttk.Scrollbar(parent, orient=tk.VERTICAL, command=tree.yview)
                scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
                tree.configure(yscrollcommand=scrollbar.set)
                
                # Action buttons for pending requests
                if status == 'Pending':
                    action_frame = tk.Frame(parent, bg=self.colors['white'])
                    action_frame.pack(pady=10)
                    
                    tk.Label(action_frame, text="Request ID:", 
                            font=self.normal_font, bg=self.colors['white']).pack(side=tk.LEFT, padx=5)
                    
                    self.approve_entry = tk.Entry(action_frame, width=10)
                    self.approve_entry.pack(side=tk.LEFT, padx=5)
                    
                    tk.Button(action_frame, text="✓ Approve", 
                             command=self.approve_request,
                             bg=self.colors['success'], fg='white',
                             cursor='hand2').pack(side=tk.LEFT, padx=5)
                    
                    tk.Button(action_frame, text="✔️ Complete", 
                             command=self.complete_request,
                             bg=self.colors['info'], fg='white',
                             cursor='hand2').pack(side=tk.LEFT, padx=5)
            else:
                no_data_frame = tk.Frame(parent, bg=self.colors['white'])
                no_data_frame.pack(expand=True, fill=tk.BOTH, pady=50)
                
                tk.Label(no_data_frame, text="📭", font=('Arial', 48),
                        bg=self.colors['white']).pack()
                tk.Label(no_data_frame, text=f"No {status.lower()} requests found",
                        font=self.heading_font, bg=self.colors['white'],
                        fg=self.colors['dark']).pack(pady=10)
                
        except Exception as e:
            error_label = tk.Label(parent, text=f"Error: {str(e)}",
                                  font=self.normal_font, bg=self.colors['white'],
                                  fg=self.colors['danger'])
            error_label.pack(pady=20)
    
    def approve_request(self):
        """Approve a pending request"""
        request_id = self.approve_entry.get()
        
        if not request_id or not request_id.isdigit():
            messagebox.showwarning("Invalid Input", "Please enter a valid Request ID")
            return
        
        try:
            request = self.db.fetch_one("SELECT blood_group, quantity FROM request WHERE request_id = %s AND status = 'Pending'", (request_id,))
            
            if request:
                self.db.execute_query("UPDATE request SET status = 'Approved' WHERE request_id = %s", (request_id,))
                messagebox.showinfo("Success", f"Request #{request_id} has been approved")
                self.show_requests()
            else:
                messagebox.showwarning("Not Found", f"No pending request found with ID {request_id}")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def complete_request(self):
        """Complete an approved request"""
        request_id = self.approve_entry.get()
        
        if not request_id or not request_id.isdigit():
            messagebox.showwarning("Invalid Input", "Please enter a valid Request ID")
            return
        
        try:
            request = self.db.fetch_one("SELECT blood_group, quantity FROM request WHERE request_id = %s AND status = 'Approved'", (request_id,))
            
            if request:
                blood_group, quantity = request
                # Reduce stock
                self.db.execute_query("UPDATE blood_stock SET quantity = quantity - %s WHERE blood_group = %s", (quantity, blood_group))
                self.db.execute_query("UPDATE request SET status = 'Completed' WHERE request_id = %s", (request_id,))
                messagebox.showinfo("Success", f"Request #{request_id} has been completed and stock updated")
                self.show_requests()
            else:
                messagebox.showwarning("Not Found", f"No approved request found with ID {request_id}")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def show_request_form(self):
        """Show blood request form"""
        self.clear_main_frame()
        
        # Title
        title_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=50)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="🏥 Create Blood Request", 
                font=self.title_font, bg=self.colors['primary'], 
                fg='white').pack(expand=True)
        
        # Form frame
        form_frame = tk.Frame(self.main_frame, bg=self.colors['white'], relief=tk.RAISED, bd=2)
        form_frame.pack(pady=20, padx=100, fill=tk.BOTH, expand=True)
        
        # Get hospitals
        hospitals = self.db.fetch_all("SELECT hospital_id, name FROM hospital")
        
        if not hospitals:
            # Add sample hospital if none exists
            self.db.execute_query("INSERT INTO hospital (name, location, contact) VALUES (%s, %s, %s)",
                                 ("City General Hospital", "Downtown", "123-456-7890"))
            hospitals = self.db.fetch_all("SELECT hospital_id, name FROM hospital")
        
        # Form fields
        fields = [
            ("🏥 Hospital:", "request_hospital"),
            ("🩸 Blood Group:", "request_blood"),
            ("📦 Quantity (units):", "request_quantity")
        ]
        
        self.request_entries = {}
        
        for i, (label_text, field_name) in enumerate(fields):
            row_frame = tk.Frame(form_frame, bg=self.colors['white'])
            row_frame.pack(fill=tk.X, padx=20, pady=15)
            
            label = tk.Label(row_frame, text=label_text, font=self.heading_font, 
                           bg=self.colors['white'], width=20, anchor='w')
            label.pack(side=tk.LEFT, padx=10)
            
            if field_name == "request_hospital":
                entry = ttk.Combobox(row_frame, values=[f"{h[0]}: {h[1]}" for h in hospitals],
                                    font=self.normal_font, width=40)
            elif field_name == "request_blood":
                entry = ttk.Combobox(row_frame, values=['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'],
                                    font=self.normal_font, width=40)
            else:
                entry = tk.Entry(row_frame, font=self.normal_font, width=42, relief=tk.SUNKEN, bd=1)
            
            entry.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
            self.request_entries[field_name] = entry
        
        # Button frame
        button_frame = tk.Frame(form_frame, bg=self.colors['white'])
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="📤 Submit Request", command=self.save_request,
                 bg=self.colors['success'], fg='white', font=self.heading_font,
                 padx=30, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=10)
        
        tk.Button(button_frame, text="↩️ Back to Home", command=self.show_home_page,
                 bg=self.colors['danger'], fg='white', font=self.normal_font,
                 padx=20, pady=8, cursor='hand2').pack(side=tk.LEFT, padx=10)
    
    def save_request(self):
        """Save blood request to database"""
        hospital_selection = self.request_entries['request_hospital'].get()
        blood_group = self.request_entries['request_blood'].get()
        quantity = self.request_entries['request_quantity'].get()
        
        if not all([hospital_selection, blood_group, quantity]):
            messagebox.showwarning("Incomplete Data", "Please fill all fields")
            return
        
        if not quantity.isdigit() or int(quantity) < 1:
            messagebox.showwarning("Invalid Quantity", "Quantity must be a positive number")
            return
        
        try:
            hospital_id = int(hospital_selection.split(':')[0])
            quantity = int(quantity)
            request_date = datetime.now().strftime('%Y-%m-%d')
            
            query = "INSERT INTO request (hospital_id, blood_group, quantity, status, request_date) VALUES (%s, %s, %s, %s, %s)"
            cursor = self.db.execute_query(query, (hospital_id, blood_group, quantity, 'Pending', request_date))
            
            if cursor:
                messagebox.showinfo("Success", f"Blood request for {quantity} unit(s) of {blood_group} has been created successfully")
                self.show_home_page()
            else:
                messagebox.showerror("Error", "Failed to create request")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def show_donation_summary(self):
        """Show donation summary report"""
        self.clear_main_frame()
        
        # Title
        title_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=50)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="📈 Donation Summary Report", 
                font=self.title_font, bg=self.colors['primary'], 
                fg='white').pack(expand=True)
        
        try:
            summary = self.db.fetch_all("""
                SELECT blood_group, COUNT(*) as donation_count, SUM(quantity) as total_units
                FROM donation
                GROUP BY blood_group
                ORDER BY blood_group
            """)
            
            if summary:
                # Create treeview
                columns = ('Blood Group', 'Number of Donations', 'Total Units')
                tree = ttk.Treeview(self.main_frame, columns=columns, show='headings', height=10)
                
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=250, anchor='center')
                
                total_donations = 0
                total_units = 0
                
                for blood_group, donation_count, units in summary:
                    tree.insert('', tk.END, values=(blood_group, donation_count, units))
                    total_donations += donation_count
                    total_units += units
                
                tree.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
                
                # Summary footer
                summary_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
                summary_frame.pack(pady=20)
                
                tk.Label(summary_frame, text=f"📊 Total Donations: {total_donations}", 
                        font=self.heading_font, fg=self.colors['primary'],
                        bg=self.colors['bg']).pack(side=tk.LEFT, padx=20)
                tk.Label(summary_frame, text=f"💉 Total Blood Units: {total_units}", 
                        font=self.heading_font, fg=self.colors['primary'],
                        bg=self.colors['bg']).pack(side=tk.LEFT, padx=20)
            else:
                no_data_frame = tk.Frame(self.main_frame, bg=self.colors['white'])
                no_data_frame.pack(expand=True, fill=tk.BOTH, pady=100)
                
                tk.Label(no_data_frame, text="📊", font=('Arial', 48),
                        bg=self.colors['white']).pack()
                tk.Label(no_data_frame, text="No donation records found",
                        font=self.heading_font, bg=self.colors['white'],
                        fg=self.colors['danger']).pack(pady=10)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load summary: {str(e)}")
        
        # Back button
        tk.Button(self.main_frame, text="↩️ Back to Home", command=self.show_home_page,
                 bg=self.colors['danger'], fg='white', font=self.normal_font,
                 padx=20, pady=5, cursor='hand2').pack(pady=10)
    
    def show_request_stats(self):
        """Show request statistics"""
        self.clear_main_frame()
        
        # Title
        title_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=50)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="📊 Request Statistics Dashboard", 
                font=self.title_font, bg=self.colors['primary'], 
                fg='white').pack(expand=True)
        
        try:
            pending = self.db.fetch_one("SELECT COUNT(*) FROM request WHERE status = 'Pending'")[0]
            approved = self.db.fetch_one("SELECT COUNT(*) FROM request WHERE status = 'Approved'")[0]
            completed = self.db.fetch_one("SELECT COUNT(*) FROM request WHERE status = 'Completed'")[0]
            total = pending + approved + completed
            
            # Create stats display with cards
            stats_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
            stats_frame.pack(pady=30, padx=50)
            
            # Configure grid
            for i in range(4):
                stats_frame.columnconfigure(i, weight=1)
            
            stats = [
                ("📋 Total Requests", total, self.colors['info']),
                ("⏳ Pending", pending, self.colors['warning']),
                ("✓ Approved", approved, self.colors['success']),
                ("✔️ Completed", completed, self.colors['primary'])
            ]
            
            for i, (label, value, color) in enumerate(stats):
                card = tk.Frame(stats_frame, bg=self.colors['white'], relief=tk.RAISED, bd=2)
                card.grid(row=0, column=i, padx=15, pady=10, ipadx=20, ipady=15, sticky='nsew')
                
                tk.Label(card, text=label, font=self.heading_font, 
                        bg=self.colors['white'], fg=color).pack()
                tk.Label(card, text=str(value), font=('Helvetica', 32, 'bold'),
                        bg=self.colors['white'], fg=color).pack(pady=10)
            
            # Chart representation (text-based)
            chart_frame = tk.LabelFrame(self.main_frame, text="📈 Request Distribution",
                                       font=self.heading_font,
                                       bg=self.colors['white'],
                                       fg=self.colors['primary'])
            chart_frame.pack(pady=30, padx=50, fill=tk.X)
            
            if total > 0:
                pending_pct = (pending / total) * 100
                approved_pct = (approved / total) * 100
                completed_pct = (completed / total) * 100
                
                # Progress bar style
                bar_frame = tk.Frame(chart_frame, bg=self.colors['white'])
                bar_frame.pack(pady=20, padx=20, fill=tk.X)
                
                # Pending bar
                if pending > 0:
                    pending_bar = tk.Frame(bar_frame, bg=self.colors['warning'], height=30, width=int(pending_pct * 3))
                    pending_bar.pack(side=tk.LEFT)
                    tk.Label(pending_bar, text=f"Pending {pending_pct:.1f}%", 
                            bg=self.colors['warning'], fg='white').place(relx=0.5, rely=0.5, anchor='center')
                
                # Approved bar
                if approved > 0:
                    approved_bar = tk.Frame(bar_frame, bg=self.colors['success'], height=30, width=int(approved_pct * 3))
                    approved_bar.pack(side=tk.LEFT)
                    tk.Label(approved_bar, text=f"Approved {approved_pct:.1f}%", 
                            bg=self.colors['success'], fg='white').place(relx=0.5, rely=0.5, anchor='center')
                
                # Completed bar
                if completed > 0:
                    completed_bar = tk.Frame(bar_frame, bg=self.colors['primary'], height=30, width=int(completed_pct * 3))
                    completed_bar.pack(side=tk.LEFT)
                    tk.Label(completed_bar, text=f"Completed {completed_pct:.1f}%", 
                            bg=self.colors['primary'], fg='white').place(relx=0.5, rely=0.5, anchor='center')
            else:
                tk.Label(chart_frame, text="No requests found", 
                        font=self.normal_font, bg=self.colors['white'],
                        fg=self.colors['dark']).pack(pady=30)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load statistics: {str(e)}")
        
        # Back button
        tk.Button(self.main_frame, text="↩️ Back to Home", command=self.show_home_page,
                 bg=self.colors['danger'], fg='white', font=self.normal_font,
                 padx=20, pady=5, cursor='hand2').pack(pady=20)
    
    def show_user_guide(self):
        """Show user guide"""
        guide_text = """
        🩸 REDDOT BLOOD BANK MANAGEMENT SYSTEM - USER GUIDE 🩸
        
        📌 Getting Started:
        1. Register donors with their blood group and contact details
        2. Search for blood availability by blood group
        3. Create blood requests for hospitals
        4. Track all donors and blood stock levels
        
        📌 Features:
        • Donor Registration - Add new blood donors
        • Blood Search - Find donors by blood group
        • Stock Management - Track available blood units
        • Request Management - Create and track blood requests
        • Reports - View donation summaries and statistics
        
        📌 Blood Groups:
        A+, A-, B+, B-, AB+, AB-, O+, O-
        
        📌 Status Meanings:
        • Pending - Request waiting for approval
        • Approved - Request approved, ready for fulfillment
        • Completed - Request fulfilled, stock updated
        
        For technical support, contact the administrator.
        """
        messagebox.showinfo("📖 User Guide", guide_text)
    
    def show_about(self):
        """Show about dialog"""
        about_text = """
        🩸 RedDot Blood Bank Management System
        Version 1.0
        
        Developed by:
        👩‍💻 Komal Dagar (10001012024)
        👩‍💻 Micky Jha (11701012024)
        
        🏫 Department of Computer Science and Engineering
        Indira Gandhi Delhi Technical University for Women
        
        🎯 Mission: Saving lives through efficient blood management
        
        © 2024 RedDot - All Rights Reserved
        """
        messagebox.showinfo("ℹ️ About RedDot", about_text)
    
    def exit_app(self):
        """Exit the application"""
        if messagebox.askyesno("Exit", "Are you sure you want to exit RedDot?"):
            self.db.close()
            self.root.quit()
            self.root.destroy()

def main():
    root = tk.Tk()
    app = BloodBankSystem(root)
    root.mainloop()

if __name__ == "__main__":
    main()