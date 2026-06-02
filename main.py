"""
main.py  —  To Do List con PySide6
Usa: todo_view.py (generado por pyside6-uic) + todo_styles.qss
"""

import sys
import os
from dataclasses import dataclass, field
from typing import List

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QListWidgetItem, QMessageBox
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QColor, QFont

from ui.todo_view import Ui_MainWindow  # generado por pyside6-uic


# ──────────────────────────────────────────────
#  Modelo de datos
# ──────────────────────────────────────────────
@dataclass
class Task:
    text: str
    category: str
    priority: int
    done: bool = False


# ──────────────────────────────────────────────
#  Controlador / Vista principal
# ──────────────────────────────────────────────
class TodoWindow(QMainWindow):

    DONE_COLOR   = QColor("#b0b0b0")
    DONE_BG      = QColor("#f0f0f0")
    NORMAL_COLOR = QColor("#3a3060")

    PRIORITY_STARS = {1: "★☆☆☆☆", 2: "★★☆☆☆", 3: "★★★☆☆", 4: "★★★★☆", 5: "★★★★★"}

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.tasks: List[Task] = []

        self._load_stylesheet()
        self._connect_signals()
        self._update_stats()

        # Tamaño mínimo agradable
        self.setMinimumSize(QSize(420, 600))

    # ── Stylesheet ──────────────────────────────
    def _load_stylesheet(self):
        qss_path = os.path.join(os.path.dirname(__file__), "todo_styles.qss")
        try:
            with open(qss_path, "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except FileNotFoundError:
            print(f"[WARNING] No se encontró {qss_path}")

    # ── Señales ─────────────────────────────────
    def _connect_signals(self):
        self.ui.addButton.clicked.connect(self._add_task)
        self.ui.taskInput.returnPressed.connect(self._add_task)
        self.ui.completeButton.clicked.connect(self._toggle_done)
        self.ui.deleteButton.clicked.connect(self._delete_task)
        self.ui.clearDoneButton.clicked.connect(self._clear_done)
        self.ui.searchInput.textChanged.connect(self._apply_filter)
        self.ui.showCompletedCheck.stateChanged.connect(self._apply_filter)

    # ── Agregar tarea ────────────────────────────
    def _add_task(self):
        text = self.ui.taskInput.text().strip()
        if not text:
            self.ui.taskInput.setFocus()
            self.statusBar().showMessage("⚠️  Escribe una tarea primero.", 2500)
            return

        category = self.ui.categoryCombo.currentText()
        priority = self.ui.prioritySpinBox.value()

        task = Task(text=text, category=category, priority=priority)
        self.tasks.append(task)

        self.ui.taskInput.clear()
        self.ui.taskInput.setFocus()

        self._apply_filter()
        self._update_stats()
        self.statusBar().showMessage(f"✅  Tarea añadida: «{text}»", 2000)

    # ── Marcar como hecha ────────────────────────
    def _toggle_done(self):
        item = self.ui.taskList.currentItem()
        if item is None:
            self.statusBar().showMessage("⚠️  Selecciona una tarea primero.", 2000)
            return

        idx = item.data(Qt.UserRole)
        task = self.tasks[idx]
        task.done = not task.done

        self._apply_filter()
        self._update_stats()
        state = "completada ✓" if task.done else "pendiente"
        self.statusBar().showMessage(f"Tarea marcada como {state}.", 2000)

    # ── Eliminar tarea ───────────────────────────
    def _delete_task(self):
        item = self.ui.taskList.currentItem()
        if item is None:
            self.statusBar().showMessage("⚠️  Selecciona una tarea primero.", 2000)
            return

        idx = item.data(Qt.UserRole)
        task = self.tasks[idx]

        reply = QMessageBox.question(
            self,
            "Eliminar tarea",
            f"¿Eliminar «{task.text}»?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            self.tasks.pop(idx)
            self._apply_filter()
            self._update_stats()
            self.statusBar().showMessage("🗑  Tarea eliminada.", 2000)

    # ── Limpiar completadas ──────────────────────
    def _clear_done(self):
        done_count = sum(1 for t in self.tasks if t.done)
        if done_count == 0:
            self.statusBar().showMessage("No hay tareas completadas que borrar.", 2000)
            return

        reply = QMessageBox.question(
            self,
            "Limpiar completadas",
            f"¿Eliminar {done_count} tarea(s) completada(s)?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            self.tasks = [t for t in self.tasks if not t.done]
            self._apply_filter()
            self._update_stats()
            self.statusBar().showMessage(f"🌸  {done_count} tarea(s) eliminada(s).", 2000)

    # ── Filtrar / refrescar lista ────────────────
    def _apply_filter(self):
        search = self.ui.searchInput.text().strip().lower()
        show_done = self.ui.showCompletedCheck.isChecked()

        self.ui.taskList.clear()

        for idx, task in enumerate(self.tasks):
            if task.done and not show_done:
                continue
            if search and search not in task.text.lower() and search not in task.category.lower():
                continue

            label = self._build_label(task)
            item = QListWidgetItem(label)
            item.setData(Qt.UserRole, idx)
            item.setSizeHint(QSize(0, 48))

            # Estilo de ítem completado
            if task.done:
                item.setForeground(self.DONE_COLOR)
                item.setBackground(self.DONE_BG)
                font = item.font()
                font.setStrikeOut(True)
                item.setFont(font)
            else:
                item.setForeground(self.NORMAL_COLOR)

            self.ui.taskList.addItem(item)

    def _build_label(self, task: Task) -> str:
        done_mark = "✓ " if task.done else ""
        stars = self.PRIORITY_STARS.get(task.priority, "")
        return f"{done_mark}{task.text}   {stars}   {task.category}"

    # ── Estadísticas ─────────────────────────────
    def _update_stats(self):
        total = len(self.tasks)
        done  = sum(1 for t in self.tasks if t.done)
        self.ui.statsLabel.setText(f"{total} tarea(s) • {done} completada(s)")


# ──────────────────────────────────────────────
#  Punto de entrada
# ──────────────────────────────────────────────
def main():
    app = QApplication(sys.argv)
    app.setApplicationName("My To Do List")
    app.setApplicationVersion("1.0")

    window = TodoWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
