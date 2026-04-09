import sys
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFrame, QFileDialog, QListWidget,
    QMessageBox
)
from PySide6.QtCore import Qt
import image_loader

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("User Interface Module")
        self.resize(1000, 700)

        # 1. Menu Bar (Top)
        self.create_menu_bar()

        # Main Central Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout is vertical (Top row for buttons, then main area)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(5, 5, 5, 5)
        main_layout.setSpacing(5)

        # 2. Second Row with Buttons
        button_row = QHBoxLayout()
        image_view_btn = QPushButton("Image View")
        graphs_view_btn = QPushButton("Graphs View")
        button_row.addWidget(image_view_btn)
        button_row.addWidget(graphs_view_btn)
        button_row.addStretch() # Push buttons to the left
        
        main_layout.addLayout(button_row)

        # 3. Main Workspace Area (Horizontal: Left Sidebar + Main Workspace)
        workspace_layout = QHBoxLayout()
        
        # Left Sidebar (Placeholder for file handling)
        self.left_sidebar = QFrame()
        self.left_sidebar.setFrameShape(QFrame.StyledPanel)
        self.left_sidebar.setFixedWidth(200)
        
        self.sidebar_layout = QVBoxLayout(self.left_sidebar)
        self.sidebar_label = QLabel("Loaded Images")
        self.sidebar_label.setAlignment(Qt.AlignCenter)
        self.sidebar_layout.addWidget(self.sidebar_label)

        # List Widget for image filenames
        self.image_list_widget = QListWidget()
        self.sidebar_layout.addWidget(self.image_list_widget)
        
        # Main Workspace
        self.main_workspace = QFrame()
        self.main_workspace.setFrameShape(QFrame.StyledPanel)
        
        workspace_inner_layout = QVBoxLayout(self.main_workspace)
        workspace_label = QLabel("Main Workspace")
        workspace_label.setAlignment(Qt.AlignCenter)
        workspace_inner_layout.addWidget(workspace_label)

        workspace_layout.addWidget(self.left_sidebar)
        workspace_layout.addWidget(self.main_workspace)
        
        main_layout.addLayout(workspace_layout)

    def create_menu_bar(self):
        menu_bar = self.menuBar()
        
        home_menu = menu_bar.addMenu("Home")
        tools_menu = menu_bar.addMenu("Tools")
        clustering_menu = menu_bar.addMenu("Clustering")
        analysis_menu = menu_bar.addMenu("Analysis")
        
        # Load Folder action in Home menu
        load_folder_action = home_menu.addAction("Load Folder...")
        load_folder_action.triggered.connect(self.load_images_folder)

        tools_menu.addAction("Tools Placeholder")
        clustering_menu.addAction("Clustering Placeholder")
        analysis_menu.addAction("Analysis Placeholder")

    def load_images_folder(self):
        folder_path = QFileDialog.getExistingDirectory(self, "Select Folder Containing Images")
        if folder_path:
            filenames, images, warnings = image_loader.load_images_from_folder(folder_path)
            
            # Clear existing list
            self.image_list_widget.clear()
            
            # Add new filenames
            self.image_list_widget.addItems(filenames)
            
            # Show warnings if any
            if warnings:
                warning_message = "\n".join(warnings)
                QMessageBox.warning(self, "Image Loading Warnings", 
                                    f"The following issues were found:\n\n{warning_message}")
            
            # If no images loaded and no warnings (e.g., empty folder)
            if not filenames and not warnings:
                QMessageBox.information(self, "Image Loading", "No suitable images were found in the selected folder.")
