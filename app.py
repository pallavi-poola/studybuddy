
import streamlit as st
import database

# Page configuration
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

# Initialize database
database.create_tables()

# Dark Mode Styling
st.markdown("""
<style>
.stApp {
    background-color: #17191f;
    color: #f5f5f5;
}

[data-testid="stSidebar"] {
    background-color: #20232b;
}

h1, h2, h3, h4, p, label, span {
    color: #f5f5f5;
}

[data-testid="stMetric"] {
    background-color: #292d36;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #414653;
}

.stTextInput input {
    background-color: #292d36;
    color: white;
}

.stButton button {
    background-color: #414653;
    color: white;
    border-radius: 8px;
    border: 1px solid #596171;
}

.stButton button:hover {
    background-color: #596171;
    color: white;
}

.stProgress > div > div {
    background-color: #8babb8;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("📚 StudyBuddy")
st.sidebar.caption("Your Smart Study Planner")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "My Subjects", "My Tasks", "study Timetable"]
)
st.write("selected page:", page)

st.sidebar.divider()
st.sidebar.write("Stay focused. Keep learning! ✨")


# Get database information
subjects = database.get_subjects()
tasks = database.get_tasks()

total_subjects = len(subjects)
total_tasks = len(tasks)
completed_tasks = sum(task[2] for task in tasks)

if total_tasks > 0:
    progress = completed_tasks / total_tasks
else:
    progress = 0


# DASHBOARD

if page == "Dashboard":

    name = st.text_input(
        "Enter your name",
        placeholder="Type your name here..."
    )

    if name.strip():
        st.title(f"👋 Welcome, {name}!")
    else:
        st.title("👋 Welcome to StudyBuddy")

    st.write("Plan your studies and achieve your goals!")


    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📚 Total Subjects", total_subjects)

    with col2:
        st.metric("📝 Total Tasks", total_tasks)


    with col3:
        st.metric("✅ Completed Tasks", completed_tasks)

    st.divider()

    st.subheader("⏰ My Daily Study Goal")

    study_hours = st.number_input(
        "How many hours do you want to study today?",
        min_value=1,
        max_value=12,
        value=2
    )

    st.success(f"Your daily study goal is {study_hours} hours! 🎯")

    hours_studied = st.number_input(
        "How many hours did you study today?",
        min_value=0.0,
        max_value=12.0,
        value=0.0,
        step=0.5
    )

    if hours_studied >= study_hours:
        st.success("🎉 Daily study goal achieved!")

    else:
        st.info(
            f"You studied {hours_studied} hours. "
            f"Keep going! {study_hours - hours_studied} hours remaining."
        )

    study_completion = min(hours_studied / study_hours, 1.0)

    st.progress(study_completion)

    st.write(f"Study goal progress: {int(study_completion * 100)}%")


    st.subheader("📊 Your Study Progress")

    st.progress(progress)

    st.write(f"{int(progress * 100)}% completed")


    st.divider()

    st.subheader("✨ Quick Overview")

    if total_subjects == 0:
        st.info("You haven't added any subjects yet.")

    else:
        st.write("Your Subjects:")

        for subject in subjects:
            st.write(f"📖 {subject[1]}")

    st.divider()

    st.subheader("🎯 Motivation")

    st.write(
        "Small steps every day lead to big achievements. "
        "Keep learning and never give up!"
    )


# MY SUBJECTS
elif page == "My Subjects":

    st.title("📚 My Subjects")
    st.write("Manage all your academic subjects here.")

    st.subheader("➕ Add a New Subject")

    with st.form("subject_form"):
        subject_name = st.text_input(
            "Enter subject name",
            placeholder="Example: Python"
        )

        add_button = st.form_submit_button("Add Subject")

        if add_button:
            if subject_name.strip():
                database.add_subject(subject_name.strip())
                st.success("Subject added successfully!")
                st.rerun()
            else:
                st.warning("Please enter a subject name.")

    st.divider()

    st.subheader("📖 Your Subject List")

    subjects = database.get_subjects()

    if subjects:

        for subject in subjects:

            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(f"📘 {subject[1]}")

            with col2:
                if st.button(
                    "Delete",
                    key=f"delete_subject_{subject[0]}"
                ):
                    database.delete_subject(subject[0])
                    st.success("Subject deleted!")
                    st.rerun()

    else:
        st.info("No subjects added yet. Add your first subject above!")


# MY TASKS
elif page == "My Tasks":

    st.title("📝 My Study Tasks")
    st.write("Create tasks and track your daily progress.")

    st.subheader("➕ Add a New Task")

    with st.form("task_form"):
        task_name = st.text_input(
            "Enter your task",
            placeholder="Example: Complete Python loops"
        )

        add_button = st.form_submit_button("Add Task")

        if add_button:
            if task_name.strip():
                database.add_task(task_name.strip())
                st.success("Task added successfully!")
                st.rerun()
            else:
                st.warning("Please enter a task.")

    st.divider()

    st.subheader("📋 Your Task List")

    tasks = database.get_tasks()

    if tasks:

        for task in tasks:

            col1, col2 = st.columns([4, 1])

            with col1:
                is_completed = st.checkbox(
                    task[1],
                    value=bool(task[2]),
                    key=f"task_{task[0]}"
                )

                if is_completed != bool(task[2]):
                    database.update_task_status(
                        task[0],
                        int(is_completed)
                    )
                    st.rerun()

            with col2:
                if st.button(
                    "Delete",
                    key=f"delete_task_{task[0]}"
                ):
                    database.delete_task(task[0])
                    st.rerun()

        st.divider()

        st.write(
            f"Completed: {completed_tasks} / {total_tasks} tasks"
        )

    else:
        st.info("No tasks yet. Add your first study task above!")

# STUDY TIMETABLE
# STUDY TIMETABLE
elif page.strip().lower() == "study timetable":

    st.title("📅 My Study Timetable")
    st.write("Plan your daily study schedule!")

    if "timetable" not in st.session_state:
        st.session_state.timetable = []

    if "edit_schedule" not in st.session_state:
        st.session_state.edit_schedule = None

    st.subheader("➕ Add a Study Schedule")

    with st.form("timetable_form"):

        subject = st.text_input("Subject")
        topic = st.text_input("Topic to study")
        study_time = st.time_input("Study Time")

        add_schedule = st.form_submit_button("Add to Timetable")

        if add_schedule:
            if subject.strip() and topic.strip():

                st.session_state.timetable.append({
                    "subject": subject.strip(),
                    "topic": topic.strip(),
                    "time": study_time.strftime("%I:%M %p")
                })

                st.success("Schedule added successfully!")
                st.rerun()

            else:
                st.warning("Please enter subject and topic.")

    st.divider()
    st.subheader("📚 My Daily Schedule")

    if st.session_state.timetable:

        for i, item in enumerate(st.session_state.timetable):

            col1, col2, col3 = st.columns([3, 1, 1])

            with col1:
                st.write(
                    f"⏰ {item['time']} | "
                    f"📖 {item['subject']} | "
                    f"📝 {item['topic']}"
                )

            with col2:
                if st.button("Edit", key=f"edit_{i}"):
                    st.session_state.edit_schedule = i
                    st.rerun()

            with col3:
                if st.button("Delete", key=f"delete_{i}"):
                    st.session_state.timetable.pop(i)
                    st.session_state.edit_schedule = None
                    st.rerun()

    else:
        st.info("Your timetable is empty.")

    if st.session_state.edit_schedule is not None:

        i = st.session_state.edit_schedule
        item = st.session_state.timetable[i]

        st.divider()
        st.subheader("✏️ Edit Study Session")

        with st.form("edit_timetable_form"):

            new_subject = st.text_input(
                "Subject",
                value=item["subject"]
            )

            new_topic = st.text_input(
                "Topic",
                value=item["topic"]
            )

            from datetime import datetime

            current_time = datetime.strptime(
                item["time"], "%I:%M %p"
            ).time()

            new_time = st.time_input(
                "Study Time",
                value=current_time
            )

            save_changes = st.form_submit_button("Save Changes")

            if save_changes:

                if new_subject.strip() and new_topic.strip():

                    st.session_state.timetable[i] = {
                        "subject": new_subject.strip(),
                        "topic": new_topic.strip(),
                        "time": new_time.strftime("%I:%M %p")
                    }

                    st.session_state.edit_schedule = None

                    st.success("Session updated successfully!")
                    st.rerun()

                else:
                    st.warning("Please fill in all fields.")