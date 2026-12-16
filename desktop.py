
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
from tkcalendar import Calendar


class DayScheduler:

    def __init__(self, root):

        self.root = root
        self.root.title("Day Scheduler")
        self.root.geometry("950x700")
        self.root.minsize(750, 600)

        # Tkinter theme
        self.style = ttk.Style(self.root)
        self.style.theme_use("clam")

        # List to store tasks
        self.tasks = []

        # Reminder settings
        self.reminder_seconds = 300

        # Create application sections
        self.create_header()
        self.create_summary()
        self.create_input_frame()
        self.create_action_frame()
        self.create_schedule_frame()

        # Start checking reminders
        self.root.after(1000, self.check_reminders)

    # =====================================
    # HEADER
    # =====================================

    def create_header(self):

        self.header_frame = ttk.Frame(self.root)

        self.header_frame.pack(
            fill="x", padx=25, pady=15
        )

        ttk.Label(
            self.header_frame,
            text="Scheduling System",
            font=("Arial", 30, "bold")
        ).grid(row=0, column=0, sticky="w")

        # Store selected date
        self.selected_date = tk.StringVar(
            value=datetime.now().strftime("%d-%m-%Y")
        )

        ttk.Label(
            self.header_frame,
            text="Planning Date:"
        ).grid(row=1, column=0, sticky="w")

        # Date selection button
        self.date_button = ttk.Button(
            self.header_frame,
            textvariable=self.selected_date,
            command=self.open_calendar
        )

        self.date_button.grid(
            row=2, column=0,
            pady=5, sticky="w"
        )

    # =====================================
    # CALENDAR WINDOW
    # =====================================

    def open_calendar(self):

        calendar_window = tk.Toplevel(self.root)

        calendar_window.title("Select Planning Date")
        calendar_window.geometry("350x320")
        calendar_window.transient(self.root)

        selected = datetime.strptime(
            self.selected_date.get(),
            "%d-%m-%Y"
        )

        calendar = Calendar(
            calendar_window,
            selectmode="day",
            year=selected.year,
            month=selected.month,
            day=selected.day,
            date_pattern="dd-mm-yyyy",
            background="#2563eb",
            foreground="white",
            normalbackground="white",
            normalforeground="black",
            weekendbackground="#eeeeee",
            weekendforeground="black",
            headersbackground="#dddddd",
            headersforeground="black",
            selectbackground="#2563eb",
            selectforeground="white",
            othermonthbackground="#eeeeee",
            othermonthforeground="#999999"
        )

        calendar.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        def select_date():

            self.selected_date.set(
                calendar.get_date()
            )

            calendar_window.destroy()

            self.display_schedule()

        ttk.Button(
            calendar_window,
            text="Select Date",
            command=select_date
        ).pack(pady=10)

        calendar_window.wait_visibility()
        calendar_window.grab_set()
        calendar_window.lift()

    # =====================================
    # SUMMARY FRAME
    # =====================================

    def create_summary(self):

        self.summary_frame = ttk.Frame(self.root)

        self.summary_frame.pack(
            fill="x", padx=25, pady=10
        )

        for col in range(3):

            self.summary_frame.columnconfigure(
                col, weight=1
            )

        # Total tasks
        ttk.Label(
            self.summary_frame,
            text="Total Tasks"
        ).grid(row=0, column=0)

        self.total_label = ttk.Label(
            self.summary_frame,
            text="0",
            font=("Arial", 26, "bold")
        )

        self.total_label.grid(row=1, column=0)

        # Planned time
        ttk.Label(
            self.summary_frame,
            text="Planned Time"
        ).grid(row=0, column=1)

        self.time_label = ttk.Label(
            self.summary_frame,
            text="0h 0m",
            font=("Arial", 26, "bold")
        )

        self.time_label.grid(row=1, column=1)

        # Completed tasks
        ttk.Label(
            self.summary_frame,
            text="Completed"
        ).grid(row=0, column=2)

        self.completed_label = ttk.Label(
            self.summary_frame,
            text="0/0",
            font=("Arial", 26, "bold")
        )

        self.completed_label.grid(row=1, column=2)

    # =====================================
    # INPUT FRAME
    # =====================================

    def create_input_frame(self):

        self.input_frame = ttk.LabelFrame(
            self.root,
            text="Add a New Task",
            padding=15
        )

        self.input_frame.pack(
            fill="x", padx=25, pady=10
        )

        self.input_frame.columnconfigure(
            0, weight=1
        )

        self.input_frame.columnconfigure(
            1, weight=1
        )

        # Start time label
        ttk.Label(
            self.input_frame,
            text="Start Time (HH:MM):"
        ).grid(
            row=0, column=0,
            padx=5, pady=5, sticky="w"
        )

        # =====================================
        # TIME SELECTION FRAME
        # =====================================

        self.time_frame = ttk.Frame(
            self.input_frame
        )

        self.time_frame.grid(
            row=1, column=0,
            padx=5, pady=5, sticky="w"
        )

        # Hour selector
        self.hour_spin = ttk.Spinbox(
            self.time_frame,
            from_=0,
            to=23,
            format="%02.0f",
            width=5,
            wrap=True,
            state="readonly",
            font=("Arial", 14)
        )

        self.hour_spin.pack(side="left")

        # Separator between hour and minute
        ttk.Label(
            self.time_frame,
            text=":",
            font=("Arial", 14, "bold")
        ).pack(side="left", padx=5)

        # Minute selector
        self.minute_spin = ttk.Spinbox(
            self.time_frame,
            from_=0,
            to=59,
            format="%02.0f",
            width=5,
            wrap=True,
            state="readonly",
            font=("Arial", 14)
        )

        self.minute_spin.pack(side="left")

        # Set current time by default
        now = datetime.now()

        self.hour_spin.set(
            now.strftime("%H")
        )

        self.minute_spin.set(
            now.strftime("%M")
        )

        # =====================================
        # DURATION
        # =====================================

        ttk.Label(
            self.input_frame,
            text="Duration (minutes)"
        ).grid(
            row=0, column=1,
            padx=5, pady=5, sticky="w"
        )

        self.duration_entry = ttk.Entry(
            self.input_frame
        )

        self.duration_entry.grid(
            row=1, column=1,
            padx=5, pady=5, sticky="ew"
        )

        # =====================================
        # TASK NAME
        # =====================================

        ttk.Label(
            self.input_frame,
            text="Task Name"
        ).grid(
            row=2, column=0,
            padx=5, sticky="w"
        )

        self.task_entry = ttk.Entry(
            self.input_frame
        )

        self.task_entry.grid(
            row=3, column=0,
            columnspan=2,
            padx=5, pady=5, sticky="ew"
        )

        # Add task button
        self.add_button = ttk.Button(
            self.input_frame,
            text="+ Add Task",
            command=self.add_task
        )

        self.add_button.grid(
            row=4, column=0,
            columnspan=2,
            pady=10, sticky="ew"
        )

    # =====================================
    # SCHEDULE FRAME
    # =====================================

    def create_schedule_frame(self):

        self.schedule_frame = ttk.LabelFrame(
            self.root,
            text=f"Schedule for {self.selected_date.get()}",
            padding=10
        )

        self.schedule_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        columns = (
            "start",
            "end",
            "task",
            "duration",
            "status"
        )

        self.tree = ttk.Treeview(
            self.schedule_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # Column headings
        self.tree.heading(
            "start", text="Start Time"
        )

        self.tree.heading(
            "end", text="End Time"
        )

        self.tree.heading(
            "task", text="Task"
        )

        self.tree.heading(
            "duration", text="Duration"
        )

        self.tree.heading(
            "status", text="Status"
        )

        # Column configuration
        self.tree.column(
            "start",
            width=100,
            anchor="center",
            stretch=False
        )

        self.tree.column(
            "end",
            width=100,
            anchor="center",
            stretch=False
        )

        self.tree.column(
            "task",
            width=300,
            anchor="w",
            stretch=True
        )

        self.tree.column(
            "duration",
            width=100,
            anchor="center",
            stretch=False
        )

        self.tree.column(
            "status",
            width=130,
            anchor="center",
            stretch=False
        )

        # Vertical scrollbar
        scrollbar = ttk.Scrollbar(
            self.schedule_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

    # =====================================
    # ACTION FRAME
    # =====================================

    def create_action_frame(self):

        self.action_frame = ttk.Frame(self.root)

        self.action_frame.pack(
            side="bottom",
            fill="x",
            padx=25,
            pady=15
        )

        ttk.Button(
            self.action_frame,
            text="Refresh Schedule",
            command=self.display_schedule
        ).pack(side="left", padx=5)

        ttk.Button(
            self.action_frame,
            text="Delete Task",
            command=self.delete_task
        ).pack(side="left", padx=5)

        ttk.Button(
            self.action_frame,
            text="Mark Completed",
            command=self.mark_completed
        ).pack(side="left", padx=5)

        ttk.Button(
            self.action_frame,
            text="Clear All",
            command=self.clear_all
        ).pack(side="right", padx=5)

    # =====================================
    # ADD TASK
    # =====================================

    def add_task(self):

        task = self.task_entry.get().strip()

        try:

            duration = int(
                self.duration_entry.get()
            )

            if not task or duration <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Enter a task and positive duration."
            )

            return

        if self.get_start_time() is None:
            return

        # Store task with reminder information
        self.tasks.append({
            "name": task,
            "duration": duration,
            "status": "Pending",
            "start_time": None,
            "reminded": False
        })

        # Clear input fields
        self.task_entry.delete(0, tk.END)
        self.duration_entry.delete(0, tk.END)

        # Update schedule
        self.display_schedule()

        self.task_entry.focus_set()

    # =====================================
    # GET SELECTED DATE AND TIME
    # =====================================

    def get_start_time(self):

        try:

            # Get selected date
            selected_date = datetime.strptime(
                self.selected_date.get(),
                "%d-%m-%Y"
            ).date()

            # Get selected hour
            hour = int(
                self.hour_spin.get()
            )

            # Get selected minute
            minute = int(
                self.minute_spin.get()
            )

            # Combine date and time
            return datetime(
                selected_date.year,
                selected_date.month,
                selected_date.day,
                hour,
                minute
            )

        except ValueError:

            messagebox.showerror(
                "Invalid Date or Time",
                "Please select a valid date and time."
            )

            return None

    # =====================================
    # DISPLAY SCHEDULE
    # =====================================

    def display_schedule(self):

        current_time = self.get_start_time()

        if current_time is None:
            return

        # Update schedule heading
        self.schedule_frame.configure(
            text=f"Schedule for {self.selected_date.get()}"
        )

        # Remove existing table rows
        for item in self.tree.get_children():

            self.tree.delete(item)

        # Insert updated schedule
        for index, task in enumerate(self.tasks):

            # Store scheduled starting time
            # Reset reminder only if time changes
            if task["start_time"] != current_time:

                task["start_time"] = current_time
                task["reminded"] = False

            # Calculate ending time
            end_time = current_time + timedelta(
                minutes=task["duration"]
            )

            self.tree.insert(
                "",
                tk.END,
                iid=str(index),
                values=(
                    current_time.strftime("%H:%M"),
                    end_time.strftime("%H:%M"),
                    task["name"],
                    task["duration"],
                    task["status"]
                )
            )

            # Starting time of next task
            current_time = end_time

        self.update_summary()

    # =====================================
    # UPDATE SUMMARY
    # =====================================

    def update_summary(self):

        total = len(self.tasks)

        total_minutes = sum(
            task["duration"]
            for task in self.tasks
        )

        hours, minutes = divmod(
            total_minutes, 60
        )

        completed = sum(
            task["status"] == "Completed"
            for task in self.tasks
        )

        self.total_label.configure(
            text=str(total)
        )

        self.time_label.configure(
            text=f"{hours}h {minutes}m"
        )

        self.completed_label.configure(
            text=f"{completed}/{total}"
        )

    # =====================================
    # DELETE TASK
    # =====================================

    def delete_task(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a task."
            )

            return

        if self.get_start_time() is None:
            return

        index = int(selected[0])

        self.tasks.pop(index)

        self.display_schedule()

    # =====================================
    # MARK COMPLETED
    # =====================================

    def mark_completed(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a task."
            )

            return

        if self.get_start_time() is None:
            return

        index = int(selected[0])

        self.tasks[index]["status"] = "Completed"

        self.display_schedule()

    # =====================================
    # CLEAR ALL TASKS
    # =====================================

    def clear_all(self):

        confirm = messagebox.askyesno(
            "Clear All",
            "Do you want to delete all tasks?"
        )

        if confirm:

            self.tasks.clear()

            for item in self.tree.get_children():

                self.tree.delete(item)

            self.update_summary()

    # =====================================
    # CHECK REMINDERS
    # =====================================

    def check_reminders(self):

        # Get current date and time
        now = datetime.now()

        # Check all scheduled tasks
        for task in self.tasks:

            # Skip tasks without starting time
            if task["start_time"] is None:
                continue

            # Skip completed tasks
            if task["status"] == "Completed":
                continue

            # Skip tasks already reminded
            if task["reminded"]:
                continue

            # Calculate reminder time
            reminder_time = (
                task["start_time"]
                - timedelta(
                    seconds=self.reminder_seconds
                )
            )

            # Compare current time and reminder time
            if reminder_time <= now < task["start_time"]:

                # Prevent repeated reminders
                task["reminded"] = True

                # Call reminder with actual task name
                self.show_reminder(task["name"])

        # Repeat checking after one second
        self.root.after(
            1000,
            self.check_reminders
        )

    # =====================================
    # SHOW REMINDER ALARM
    # =====================================

    def show_reminder(self, task_name):

        # Play alarm sound
        self.root.bell()

        # Create a non-blocking reminder window
        reminder_window = tk.Toplevel(self.root)

        reminder_window.title("Task Reminder")
        reminder_window.geometry("380x200")
        reminder_window.resizable(False, False)
        reminder_window.transient(self.root)

        ttk.Label(
            reminder_window,
            text="Task Reminder",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        ttk.Label(
            reminder_window,
            text=f"Your task is about to start:",
            font=("Arial", 13)
        ).pack(pady=5)

        ttk.Label(
            reminder_window,
            text=task_name,
            font=("Arial", 18, "bold"),
            wraplength=340
        ).pack(pady=5)

        ttk.Button(
            reminder_window,
            text="Dismiss",
            command=reminder_window.destroy
        ).pack(pady=15)

        reminder_window.attributes(
            "-topmost", True
        )

        reminder_window.lift()


# =====================================
# START APPLICATION
# =====================================

if __name__ == "__main__":

    root = tk.Tk()

    app = DayScheduler(root)

    root.mainloop()
