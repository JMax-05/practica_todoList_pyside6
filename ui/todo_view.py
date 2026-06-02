# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'todo_view.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
##
## NOTE: setContentsMargins(n) → setContentsMargins(n,n,n,n) patched for PySide6 compat.
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox,
    QFrame, QHBoxLayout, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(480, 720)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.mainLayout = QVBoxLayout(self.centralwidget)
        self.mainLayout.setSpacing(0)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(0, 0, 0, 0)
        self.headerFrame = QFrame(self.centralwidget)
        self.headerFrame.setObjectName(u"headerFrame")
        self.headerFrame.setFrameShape(QFrame.StyledPanel)
        self.headerLayout = QVBoxLayout(self.headerFrame)
        self.headerLayout.setObjectName(u"headerLayout")
        self.headerLayout.setContentsMargins(16, 16, 16, 16)
        self.titleLabel = QLabel(self.headerFrame)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setAlignment(Qt.AlignCenter)

        self.headerLayout.addWidget(self.titleLabel)

        self.subtitleLabel = QLabel(self.headerFrame)
        self.subtitleLabel.setObjectName(u"subtitleLabel")
        self.subtitleLabel.setAlignment(Qt.AlignCenter)

        self.headerLayout.addWidget(self.subtitleLabel)


        self.mainLayout.addWidget(self.headerFrame)

        self.inputFrame = QFrame(self.centralwidget)
        self.inputFrame.setObjectName(u"inputFrame")
        self.inputFrame.setFrameShape(QFrame.StyledPanel)
        self.inputLayout = QVBoxLayout(self.inputFrame)
        self.inputLayout.setSpacing(10)
        self.inputLayout.setObjectName(u"inputLayout")
        self.inputLayout.setContentsMargins(16, 16, 16, 16)
        self.taskInput = QLineEdit(self.inputFrame)
        self.taskInput.setObjectName(u"taskInput")
        self.taskInput.setMaxLength(200)

        self.inputLayout.addWidget(self.taskInput)

        self.categoryPriorityLayout = QHBoxLayout()
        self.categoryPriorityLayout.setSpacing(10)
        self.categoryPriorityLayout.setObjectName(u"categoryPriorityLayout")
        self.categoryCombo = QComboBox(self.inputFrame)
        self.categoryCombo.addItem("")
        self.categoryCombo.addItem("")
        self.categoryCombo.addItem("")
        self.categoryCombo.addItem("")
        self.categoryCombo.addItem("")
        self.categoryCombo.setObjectName(u"categoryCombo")

        self.categoryPriorityLayout.addWidget(self.categoryCombo)

        self.priorityLabel = QLabel(self.inputFrame)
        self.priorityLabel.setObjectName(u"priorityLabel")

        self.categoryPriorityLayout.addWidget(self.priorityLabel)

        self.prioritySpinBox = QSpinBox(self.inputFrame)
        self.prioritySpinBox.setObjectName(u"prioritySpinBox")
        self.prioritySpinBox.setMinimum(1)
        self.prioritySpinBox.setMaximum(5)
        self.prioritySpinBox.setValue(3)

        self.categoryPriorityLayout.addWidget(self.prioritySpinBox)


        self.inputLayout.addLayout(self.categoryPriorityLayout)

        self.addButton = QPushButton(self.inputFrame)
        self.addButton.setObjectName(u"addButton")
        self.addButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.inputLayout.addWidget(self.addButton)


        self.mainLayout.addWidget(self.inputFrame)

        self.filterFrame = QFrame(self.centralwidget)
        self.filterFrame.setObjectName(u"filterFrame")
        self.filterFrame.setFrameShape(QFrame.StyledPanel)
        self.filterLayout = QHBoxLayout(self.filterFrame)
        self.filterLayout.setSpacing(10)
        self.filterLayout.setObjectName(u"filterLayout")
        self.filterLayout.setContentsMargins(10, 10, 10, 10)
        self.searchInput = QLineEdit(self.filterFrame)
        self.searchInput.setObjectName(u"searchInput")

        self.filterLayout.addWidget(self.searchInput)

        self.showCompletedCheck = QCheckBox(self.filterFrame)
        self.showCompletedCheck.setObjectName(u"showCompletedCheck")
        self.showCompletedCheck.setChecked(True)

        self.filterLayout.addWidget(self.showCompletedCheck)


        self.mainLayout.addWidget(self.filterFrame)

        self.taskList = QListWidget(self.centralwidget)
        self.taskList.setObjectName(u"taskList")
        self.taskList.setAlternatingRowColors(False)
        self.taskList.setSelectionMode(QAbstractItemView.SingleSelection)
        self.taskList.setVerticalScrollMode(QAbstractItemView.ScrollPerPixel)
        self.taskList.setSpacing(4)

        self.mainLayout.addWidget(self.taskList)

        self.bottomFrame = QFrame(self.centralwidget)
        self.bottomFrame.setObjectName(u"bottomFrame")
        self.bottomFrame.setFrameShape(QFrame.StyledPanel)
        self.bottomLayout = QHBoxLayout(self.bottomFrame)
        self.bottomLayout.setSpacing(10)
        self.bottomLayout.setObjectName(u"bottomLayout")
        self.bottomLayout.setContentsMargins(12, 12, 12, 12)
        self.statsLabel = QLabel(self.bottomFrame)
        self.statsLabel.setObjectName(u"statsLabel")

        self.bottomLayout.addWidget(self.statsLabel)

        self.bottomSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.bottomLayout.addItem(self.bottomSpacer)

        self.completeButton = QPushButton(self.bottomFrame)
        self.completeButton.setObjectName(u"completeButton")
        self.completeButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.bottomLayout.addWidget(self.completeButton)

        self.deleteButton = QPushButton(self.bottomFrame)
        self.deleteButton.setObjectName(u"deleteButton")
        self.deleteButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.bottomLayout.addWidget(self.deleteButton)

        self.clearDoneButton = QPushButton(self.bottomFrame)
        self.clearDoneButton.setObjectName(u"clearDoneButton")
        self.clearDoneButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.bottomLayout.addWidget(self.clearDoneButton)


        self.mainLayout.addWidget(self.bottomFrame)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u2728 My To Do List", None))
        self.headerFrame.setObjectName(QCoreApplication.translate("MainWindow", u"headerFrame", None))
        self.titleLabel.setObjectName(QCoreApplication.translate("MainWindow", u"titleLabel", None))
        self.titleLabel.setText(QCoreApplication.translate("MainWindow", u"\u2728 My To Do List", None))
        self.subtitleLabel.setObjectName(QCoreApplication.translate("MainWindow", u"subtitleLabel", None))
        self.subtitleLabel.setText(QCoreApplication.translate("MainWindow", u"Stay organized, stay happy \U0001f338", None))
        self.inputFrame.setObjectName(QCoreApplication.translate("MainWindow", u"inputFrame", None))
        self.taskInput.setObjectName(QCoreApplication.translate("MainWindow", u"taskInput", None))
        self.taskInput.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Write a new task here... \U0001f337", None))
        self.categoryCombo.setItemText(0, QCoreApplication.translate("MainWindow", u"\U0001f338 Personal", None))
        self.categoryCombo.setItemText(1, QCoreApplication.translate("MainWindow", u"\U0001f4bc Work", None))
        self.categoryCombo.setItemText(2, QCoreApplication.translate("MainWindow", u"\U0001f6d2 Shopping", None))
        self.categoryCombo.setItemText(3, QCoreApplication.translate("MainWindow", u"\U0001f4aa Health", None))
        self.categoryCombo.setItemText(4, QCoreApplication.translate("MainWindow", u"\U0001f4da Study", None))

        self.categoryCombo.setObjectName(QCoreApplication.translate("MainWindow", u"categoryCombo", None))
        self.priorityLabel.setObjectName(QCoreApplication.translate("MainWindow", u"priorityLabel", None))
        self.priorityLabel.setText(QCoreApplication.translate("MainWindow", u"Priority:", None))
        self.prioritySpinBox.setObjectName(QCoreApplication.translate("MainWindow", u"prioritySpinBox", None))
#if QT_CONFIG(tooltip)
        self.prioritySpinBox.setToolTip(QCoreApplication.translate("MainWindow", u"1 = Low priority, 5 = High priority", None))
#endif // QT_CONFIG(tooltip)
        self.addButton.setObjectName(QCoreApplication.translate("MainWindow", u"addButton", None))
        self.addButton.setText(QCoreApplication.translate("MainWindow", u"+ Add Task", None))
        self.filterFrame.setObjectName(QCoreApplication.translate("MainWindow", u"filterFrame", None))
        self.searchInput.setObjectName(QCoreApplication.translate("MainWindow", u"searchInput", None))
        self.searchInput.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\U0001f50d Search tasks...", None))
        self.showCompletedCheck.setObjectName(QCoreApplication.translate("MainWindow", u"showCompletedCheck", None))
        self.showCompletedCheck.setText(QCoreApplication.translate("MainWindow", u"Show done", None))
        self.taskList.setObjectName(QCoreApplication.translate("MainWindow", u"taskList", None))
        self.bottomFrame.setObjectName(QCoreApplication.translate("MainWindow", u"bottomFrame", None))
        self.statsLabel.setObjectName(QCoreApplication.translate("MainWindow", u"statsLabel", None))
        self.statsLabel.setText(QCoreApplication.translate("MainWindow", u"0 tasks \u2022 0 done", None))
        self.completeButton.setObjectName(QCoreApplication.translate("MainWindow", u"completeButton", None))
        self.completeButton.setText(QCoreApplication.translate("MainWindow", u"\u2713 Done", None))
        self.deleteButton.setObjectName(QCoreApplication.translate("MainWindow", u"deleteButton", None))
        self.deleteButton.setText(QCoreApplication.translate("MainWindow", u"\U0001f5d1 Delete", None))
        self.clearDoneButton.setObjectName(QCoreApplication.translate("MainWindow", u"clearDoneButton", None))
        self.clearDoneButton.setText(QCoreApplication.translate("MainWindow", u"Clear Done", None))
        self.statusbar.setObjectName(QCoreApplication.translate("MainWindow", u"statusbar", None))
    # retranslateUi

