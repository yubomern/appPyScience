import sys
import psycopg2
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLineEdit, QLabel, 
                             QListWidget, QListWidgetItem, QMessageBox, 
                             QFileDialog, QComboBox, QFrame, QScrollArea,
                             QSplitter, QGroupBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPalette, QColor

class KanbanApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Database connection
        self.conn = psycopg2.connect(
            host="localhost",
            database="product_sagem",
            user="postgres",
            password="1234"
        )
        self.cursor = self.conn.cursor()
        
        # Current user and project
        self.current_user_id = None
        self.current_project_id = None
        
        # Setup UI
        self.init_ui()
        self.apply_styles()
        
    def apply_styles(self):
        """Apply CSS-like styling to the application"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            
            QGroupBox {
                font-weight: bold;
                border: 2px solid #cccccc;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
                min-width: 80px;
            }
            
            QPushButton:hover {
                background-color: #45a049;
            }
            
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            
            QPushButton[secondary="true"] {
                background-color: #2196F3;
            }
            
            QPushButton[secondary="true"]:hover {
                background-color: #1976D2;
            }
            
            QPushButton[danger="true"] {
                background-color: #f44336;
            }
            
            QPushButton[danger="true"]:hover {
                background-color: #da190b;
            }
            
            QLineEdit {
                padding: 8px;
                border: 1px solid #cccccc;
                border-radius: 4px;
                background-color: white;
                min-height: 20px;
            }
            
            QLineEdit:focus {
                border: 2px solid #4CAF50;
            }
            
            QListWidget {
                border: 1px solid #cccccc;
                border-radius: 4px;
                background-color: white;
                padding: 5px;
            }
            
            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #eeeeee;
            }
            
            QListWidget::item:selected {
                background-color: #e3f2fd;
                color: black;
            }
            
            QListWidget::item:hover {
                background-color: #f5f5f5;
            }
            
            QComboBox {
                padding: 8px;
                border: 1px solid #cccccc;
                border-radius: 4px;
                background-color: white;
                min-width: 150px;
            }
            
            QComboBox::drop-down {
                border: none;
            }
            
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #666666;
                margin-right: 5px;
            }
            
            QLabel {
                color: #333333;
                font-size: 12px;
            }
            
            QLabel[header="true"] {
                font-size: 18px;
                font-weight: bold;
                color: #2196F3;
                padding: 10px 0;
            }
            
            /* Kanban column styles */
            .KanbanColumn {
                background-color: #ebecf0;
                border-radius: 5px;
                padding: 8px;
                margin: 5px;
            }
            
            .KanbanCard {
                background-color: white;
                border-radius: 3px;
                padding: 8px;
                margin: 4px 0;
                border: 1px solid #dfe1e6;
            }
            
            .KanbanCard:hover {
                background-color: #f4f5f7;
                border-color: #4CAF50;
            }
            
            /* Login section */
            #loginSection {
                background-color: white;
                border-radius: 10px;
                padding: 30px;
                max-width: 400px;
                margin: 50px auto;
                border: 1px solid #e0e0e0;
            }
            
            /* Dashboard section */
            #dashboardSection {
                background-color: #f5f5f5;
                padding: 20px;
            }
            
            /* Status labels */
            .status-todo {
                color: #ff9800;
                font-weight: bold;
            }
            
            .status-doing {
                color: #2196F3;
                font-weight: bold;
            }
            
            .status-done {
                color: #4CAF50;
                font-weight: bold;
            }
        """)
        
    def init_ui(self):
        self.setWindowTitle("Kanban + PostgreSQL App")
        self.setGeometry(100, 100, 1200, 800)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Create stacked widget for login/dashboard
        self.stacked_widget = QWidget()
        self.stacked_layout = QVBoxLayout(self.stacked_widget)
        main_layout.addWidget(self.stacked_widget)
        
        # Setup login screen
        self.setup_login_screen()
        
        # Setup dashboard screen (initially hidden)
        self.setup_dashboard_screen()
        
        # Show login screen initially
        self.show_login_screen()
        
    def setup_login_screen(self):
        """Setup the login screen"""
        self.login_widget = QWidget()
        login_layout = QVBoxLayout(self.login_widget)
        
        # Login container
        login_container = QWidget()
        login_container.setObjectName("loginSection")
        container_layout = QVBoxLayout(login_container)
        
        # Header
        header = QLabel("Welcome to Kanban App")
        header.setProperty("header", True)
        header.setAlignment(Qt.AlignCenter)
        container_layout.addWidget(header)
        
        # Username
        container_layout.addWidget(QLabel("Username:"))
        self.login_username = QLineEdit()
        self.login_username.setPlaceholderText("Enter username")
        container_layout.addWidget(self.login_username)
        
        # Password
        container_layout.addWidget(QLabel("Password:"))
        self.login_password = QLineEdit()
        self.login_password.setPlaceholderText("Enter password")
        self.login_password.setEchoMode(QLineEdit.Password)
        container_layout.addWidget(self.login_password)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.login)
        button_layout.addWidget(login_btn)
        
        register_btn = QPushButton("Register")
        register_btn.setProperty("secondary", True)
        register_btn.clicked.connect(self.register)
        button_layout.addWidget(register_btn)
        
        container_layout.addLayout(button_layout)
        container_layout.addStretch()
        
        login_layout.addWidget(login_container)
        login_layout.addStretch()
        
    def setup_dashboard_screen(self):
        """Setup the dashboard screen"""
        self.dashboard_widget = QWidget()
        dashboard_layout = QVBoxLayout(self.dashboard_widget)
        dashboard_layout.setSpacing(20)
        
        # Header with logout button
        header_layout = QHBoxLayout()
        header_label = QLabel("Kanban Dashboard")
        header_label.setProperty("header", True)
        header_layout.addWidget(header_label)
        
        header_layout.addStretch()
        
        logout_btn = QPushButton("Logout")
        logout_btn.setProperty("danger", True)
        logout_btn.clicked.connect(self.logout)
        header_layout.addWidget(logout_btn)
        
        dashboard_layout.addLayout(header_layout)
        
        # Projects section
        projects_group = QGroupBox("Projects")
        projects_layout = QVBoxLayout()
        
        # Project creation
        project_input_layout = QHBoxLayout()
        self.project_input = QLineEdit()
        self.project_input.setPlaceholderText("Enter project name")
        project_input_layout.addWidget(self.project_input)
        
        create_project_btn = QPushButton("Create Project")
        create_project_btn.clicked.connect(self.create_project)
        project_input_layout.addWidget(create_project_btn)
        
        projects_layout.addLayout(project_input_layout)
        
        # Project list
        self.project_list = QListWidget()
        self.project_list.itemClicked.connect(self.select_project)
        projects_layout.addWidget(self.project_list)
        
        projects_group.setLayout(projects_layout)
        dashboard_layout.addWidget(projects_group)
        
        # Tasks section
        tasks_group = QGroupBox("Tasks")
        tasks_layout = QVBoxLayout()
        
        # Task creation
        task_input_layout = QHBoxLayout()
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Enter task title")
        task_input_layout.addWidget(self.task_input)
        
        add_task_btn = QPushButton("Add Task")
        add_task_btn.clicked.connect(self.add_task)
        task_input_layout.addWidget(add_task_btn)
        
        tasks_layout.addLayout(task_input_layout)
        
        # Kanban board
        kanban_layout = QHBoxLayout()
        
        # TODO Column
        self.todo_frame = QWidget()
        self.todo_frame.setProperty("class", "KanbanColumn")
        todo_layout = QVBoxLayout(self.todo_frame)
        todo_layout.addWidget(QLabel("📋 TODO"), alignment=Qt.AlignCenter)
        self.todo_list = QWidget()
        self.todo_layout_inner = QVBoxLayout(self.todo_list)
        self.todo_layout_inner.addStretch()
        todo_layout.addWidget(self.todo_list)
        
        # DOING Column
        self.doing_frame = QWidget()
        self.doing_frame.setProperty("class", "KanbanColumn")
        doing_layout = QVBoxLayout(self.doing_frame)
        doing_layout.addWidget(QLabel("⚡ DOING"), alignment=Qt.AlignCenter)
        self.doing_list = QWidget()
        self.doing_layout_inner = QVBoxLayout(self.doing_list)
        self.doing_layout_inner.addStretch()
        doing_layout.addWidget(self.doing_list)
        
        # DONE Column
        self.done_frame = QWidget()
        self.done_frame.setProperty("class", "KanbanColumn")
        done_layout = QVBoxLayout(self.done_frame)
        done_layout.addWidget(QLabel("✅ DONE"), alignment=Qt.AlignCenter)
        self.done_list = QWidget()
        self.done_layout_inner = QVBoxLayout(self.done_list)
        self.done_layout_inner.addStretch()
        done_layout.addWidget(self.done_list)
        
        kanban_layout.addWidget(self.todo_frame)
        kanban_layout.addWidget(self.doing_frame)
        kanban_layout.addWidget(self.done_frame)
        
        tasks_layout.addLayout(kanban_layout)
        tasks_group.setLayout(tasks_layout)
        dashboard_layout.addWidget(tasks_group)
        
        # Products section
        products_group = QGroupBox("Products")
        products_layout = QVBoxLayout()
        
        # Product input grid
        product_grid = QHBoxLayout()
        
        product_fields_layout = QVBoxLayout()
        
        # Product name
        self.prod_name = QLineEdit()
        self.prod_name.setPlaceholderText("Product Name")
        product_fields_layout.addWidget(self.prod_name)
        
        # Product reference
        self.prod_ref = QLineEdit()
        self.prod_ref.setPlaceholderText("Reference")
        product_fields_layout.addWidget(self.prod_ref)
        
        # Product serial number
        self.prod_sn = QLineEdit()
        self.prod_sn.setPlaceholderText("Serial Number")
        product_fields_layout.addWidget(self.prod_sn)
        
        # Product type
        self.prod_type = QComboBox()
        self.prod_type.addItems(["BBS", "AVS"])
        product_fields_layout.addWidget(self.prod_type)
        
        product_grid.addLayout(product_fields_layout)
        
        # Add product button
        add_product_btn = QPushButton("Add Product")
        add_product_btn.clicked.connect(self.add_product)
        product_grid.addWidget(add_product_btn)
        
        products_layout.addLayout(product_grid)
        products_group.setLayout(products_layout)
        
        dashboard_layout.addWidget(products_group)
        
    def show_login_screen(self):
        """Show login screen, hide dashboard"""
        # Clear existing widgets from stacked layout
        self.clear_layout(self.stacked_layout)
        self.stacked_layout.addWidget(self.login_widget)
        self.login_widget.show()
        
    def show_dashboard_screen(self):
        """Show dashboard screen, hide login"""
        self.clear_layout(self.stacked_layout)
        self.stacked_layout.addWidget(self.dashboard_widget)
        self.dashboard_widget.show()
        
    def clear_layout(self, layout):
        """Clear all widgets from a layout"""
        while layout.count():
            child = layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
                
    # =========================
    # 🔐 AUTH
    # =========================
    def register(self):
        username = self.login_username.text()
        password = self.login_password.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Warning", "Please fill all fields")
            return
            
        try:
            self.cursor.execute(
                "INSERT INTO users (username, password) VALUES (%s, %s)",
                (username, password)
            )
            self.conn.commit()
            QMessageBox.information(self, "Success", "Registered successfully!")
            self.login_username.clear()
            self.login_password.clear()
        except Exception as e:
            self.conn.rollback()
            QMessageBox.critical(self, "Error", str(e))
            
    def login(self):
        username = self.login_username.text()
        password = self.login_password.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Warning", "Please fill all fields")
            return
            
        self.cursor.execute(
            "SELECT id FROM users WHERE username=%s AND password=%s",
            (username, password)
        )
        user = self.cursor.fetchone()
        
        if user:
            self.current_user_id = user[0]
            self.show_dashboard_screen()
            self.load_projects()
        else:
            QMessageBox.critical(self, "Error", "Invalid login credentials")
            
    def logout(self):
        """Logout current user"""
        self.current_user_id = None
        self.current_project_id = None
        self.login_username.clear()
        self.login_password.clear()
        self.show_login_screen()
        
    # =========================
    # 📁 PROJECTS
    # =========================
    def create_project(self):
        name = self.project_input.text()
        
        if not name:
            QMessageBox.warning(self, "Warning", "Please enter project name")
            return
            
        self.cursor.execute(
            "INSERT INTO projects (name, user_id) VALUES (%s, %s)",
            (name, self.current_user_id)
        )
        self.conn.commit()
        self.project_input.clear()
        self.load_projects()
        
    def load_projects(self):
        self.project_list.clear()
        
        self.cursor.execute(
            "SELECT id, name FROM projects WHERE user_id=%s",
            (self.current_user_id,)
        )
        
        for project_id, name in self.cursor.fetchall():
            item = QListWidgetItem(f"{project_id} - {name}")
            item.setData(Qt.UserRole, project_id)
            self.project_list.addItem(item)
            
    def select_project(self, item):
        project_id = item.data(Qt.UserRole)
        self.current_project_id = project_id
        self.load_tasks()
        
    # =========================
    # 📊 TASKS (KANBAN)
    # =========================
    def add_task(self):
        if not self.current_project_id:
            QMessageBox.warning(self, "Warning", "Please select a project first")
            return
            
        title = self.task_input.text()
        
        if not title:
            QMessageBox.warning(self, "Warning", "Please enter task title")
            return
            
        self.cursor.execute(
            "INSERT INTO tasks (title, status, project_id) VALUES (%s, %s, %s)",
            (title, "TODO", self.current_project_id)
        )
        self.conn.commit()
        self.task_input.clear()
        self.load_tasks()
        
    def move_task(self, task_id, new_status, button):
        self.cursor.execute(
            "UPDATE tasks SET status=%s WHERE id=%s",
            (new_status, task_id)
        )
        self.conn.commit()
        self.load_tasks()
        
    def load_tasks(self):
        # Clear existing tasks
        self.clear_layout(self.todo_layout_inner)
        self.clear_layout(self.doing_layout_inner)
        self.clear_layout(self.done_layout_inner)
        
        # Add stretch to each layout
        self.todo_layout_inner.addStretch()
        self.doing_layout_inner.addStretch()
        self.done_layout_inner.addStretch()
        
        if not self.current_project_id:
            return
            
        self.cursor.execute(
            "SELECT id, title, status FROM tasks WHERE project_id=%s",
            (self.current_project_id,)
        )
        
        for task_id, title, status in self.cursor.fetchall():
            # Create task card
            card = QWidget()
            card.setProperty("class", "KanbanCard")
            card_layout = QVBoxLayout(card)
            
            # Task title
            title_label = QLabel(title)
            title_label.setWordWrap(True)
            card_layout.addWidget(title_label)
            
            # Status label
            status_label = QLabel(status)
            status_label.setProperty("class", f"status-{status.lower()}")
            card_layout.addWidget(status_label)
            
            # Move button
            if status != "DONE":
                next_status = "DOING" if status == "TODO" else "DONE"
                move_btn = QPushButton(f"→ Move to {next_status}")
                move_btn.clicked.connect(
                    lambda checked, tid=task_id, ns=next_status: 
                    self.move_task(tid, ns, move_btn)
                )
                card_layout.addWidget(move_btn)
            
            # Add to appropriate column
            if status == "TODO":
                self.todo_layout_inner.insertWidget(self.todo_layout_inner.count()-1, card)
            elif status == "DOING":
                self.doing_layout_inner.insertWidget(self.doing_layout_inner.count()-1, card)
            else:
                self.done_layout_inner.insertWidget(self.done_layout_inner.count()-1, card)
                
    # =========================
    # 📦 PRODUCTS
    # =========================
    def add_product(self):
        name = self.prod_name.text()
        ref = self.prod_ref.text()
        sn = self.prod_sn.text()
        ptype = self.prod_type.currentText()
        
        if not all([name, ref, sn]):
            QMessageBox.warning(self, "Warning", "Please fill all product fields")
            return
            
        # Open file dialog for image
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Select Product Image", 
            "", 
            "Images (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        
        if not file_path:
            return
            
        self.cursor.execute(
            """INSERT INTO products 
            (prod_name, ref, sn, prod_image, prod_type)
            VALUES (%s, %s, %s, %s, %s)""",
            (name, ref, sn, file_path, ptype)
        )
        self.conn.commit()
        
        # Clear fields
        self.prod_name.clear()
        self.prod_ref.clear()
        self.prod_sn.clear()
        
        QMessageBox.information(self, "Success", "Product added successfully!")
        
    def closeEvent(self, event):
        """Handle application close event"""
        self.cursor.close()
        self.conn.close()
        event.accept()

def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Create and show main window
    window = KanbanApp()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()