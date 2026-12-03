
#Imports

import customtkinter as ctk
import datetime
import json
import os


#for adding subjects for task

subjects = []
tasks = []
user_name = ""


ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")


app = ctk.CTk()
app.title("bakame")
app.geometry("1000x650")
app.configure(fg_color="#12121a")

#fonts for everything

font_logo = ctk.CTkFont(family="Tahoma", size=18, weight="bold")
font_nav = ctk.CTkFont(family="Tahoma", size=13)
font_section = ctk.CTkFont(family="Tahoma", size=11)
font_title = ctk.CTkFont(family="Tahoma", size=20, weight="bold")
font_sub = ctk.CTkFont(family="Tahoma", size=12)
font_stat = ctk.CTkFont(family="Tahoma", size=22, weight="bold")
font_timer = ctk.CTkFont(family="Tahoma", size=20, weight="bold")


# Timer function

timer_running= False  #tracks if timer is running or paused
timer_seconds= 25 * 60 #25 min in seconds

def start_timer():
    global timer_running, timer_seconds

    #toggles between start and pause
    
    if timer_running:
        timer_running= False
        start_btn.configure(text="▶ Start session")
    
    else:
        timer_running= True
        start_btn.configure(text="⏸ Pause")
        countdown()  # runs every 1 second using app.after(1000, countdown)


#countdown part

def countdown():
    global timer_running, timer_seconds 

    if timer_running and timer_seconds > 0:
        mins = timer_seconds // 60
        secs = timer_seconds %60
        time_text = f"{mins:02d}:{secs:02d}"
        timer_label.configure(text=f"{mins:02d}:{secs:02d}")
        timer_big.configure(text=time_text)
        timer_seconds -= 1
        app.after(1000, countdown)

    elif timer_seconds == 0 :
        timer_running = False
        timer_label.configure(text="Done! 🎉", text_color="#34d399")
        timer_big.configure(text="Done! 🎉", text_color="#34d399")
        start_btn.configure(text= "▶ Start session")
        start_btn2.configure(text="▶ Start session")
        app.after(3000, reset_timer)


#timer reset

def reset_timer():
    global timer_seconds
    timer_seconds = 25 * 60
    timer_label.configure(text="25:00", text_color="#a78bfa")
    timer_big.configure(text="25:00", text_color="#a78bfa")



#FUNCTIONS FOR TASKS AND SUBJECTS
# pop up for adding task

def open_add_task():
    popup = ctk.CTkToplevel(app)
    popup.title("Add Task")
    popup.geometry("350x380")
    popup.configure(fg_color="#1a1a28")
    popup.grab_set()

    ctk.CTkLabel(popup, text="Add a new task", font=font_title).pack(pady=(20,10), padx=20, anchor="w") #title


#task name input

    ctk.CTkLabel(popup, text="Task name", font=font_section, text_color="#5a5a7a").pack(padx=20, anchor="w") 
    task_entry = ctk.CTkEntry(popup, placeholder_text="Enter task name...", font=font_nav)
    task_entry.pack(pady=(4,10), padx=20, fill="x")

    # subject dropdown

    ctk.CTkLabel(popup, text="Subject", font=font_section, text_color="#5a5a7a").pack(pady=(10,2), padx=20, anchor="w")
    subject_var =ctk.StringVar(value ="Select subject")
    subject_dropdown = ctk.CTkOptionMenu(popup, variable=subject_var, values=subjects if subjects else ["No subject yet"], font=font_nav, fg_color="#12121a", text_color="#e0e0f0", button_color="#2a1a4a", button_hover_color="#3a2a5a", dropdown_fg_color="#1a1a28", dropdown_hover_color="#2a2a3d", dropdown_text_color="#e0e0f0")
    subject_dropdown.pack(pady=(4,10), padx=20, fill="x")

#due date dropdown

    ctk.CTkLabel(popup, text= "Due date", font=font_section, text_color="#5a5a7a").pack(padx=20, anchor="w")
    due_var = ctk.StringVar(value="Today")
    due_dropdown = ctk.CTkOptionMenu(popup, variable= due_var, values= ["Today", "Tommorow", "This week", "Later"], font= font_nav, fg_color="#12121a", text_color="#e0e0f0", button_color="#2a1a4a", button_hover_color="#3a2a5a", dropdown_fg_color="#1a1a28", dropdown_hover_color="#2a2a3d", dropdown_text_color="#e0e0f0")
    due_dropdown.pack(padx= 20, pady=(4,10))


# submit button for the pop up

    def submit():
        task_name = task_entry.get()
        subject = subject_var.get()
        due = due_var.get()
        if task_name == "" or subject in ["Select subject", "No subject yet"]:
            return           
        add_task(task_name, subject, due)
        popup.destroy()

    submit_btn = ctk.CTkButton(popup, text="+ Add Task",fg_color="#2a1a4a", hover_color="#3a2a5a", text_color="#a78bfa", font=font_nav, command=submit)
    submit_btn.pack(padx=20, pady=20, fill="x")


#dashboard_page outer (page for sidebar dashboard_page)

def show_page(page):
    dashboard_page.pack_forget()
    tasks_page.pack_forget()
    timer_page.pack_forget()
    schedule_page.pack_forget()
    settings_page.pack_forget()
    page.pack(fill="both", expand=True)



#Sidebar

sidebar = ctk.CTkFrame(app, width=200, fg_color="#0e0e16", corner_radius=0)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

#inside sidebar 

logo = ctk.CTkLabel(sidebar, text="bakame", font=font_logo)
logo.pack(pady=(30, 20), padx=20)
nav1 = ctk.CTkButton(sidebar, text="Dashboard", font=font_nav, fg_color="transparent", hover_color="#1a1a24",anchor="w",command=lambda: show_page(dashboard_page))
nav1.pack( padx=10, pady=5, fill="x")
nav2 = ctk.CTkButton(sidebar, text="My tasks", font=font_nav, fg_color="transparent", hover_color="#2a2a3d",anchor="w",command=lambda: show_page(tasks_page))
nav2.pack( padx=10, pady=5, fill="x")
nav3 = ctk.CTkButton(sidebar, text="Study timer", font=font_nav, fg_color="transparent", hover_color="#2a2a3d",anchor="w",command=lambda: show_page(timer_page))
nav3.pack( padx=10, pady=5, fill="x")
nav4 = ctk.CTkButton(sidebar, text="Schedule", font=font_nav, fg_color="transparent", hover_color="#2a2a3d",anchor="w",command=lambda: show_page(schedule_page))
nav4.pack( padx=10, pady=5, fill="x")
section = ctk.CTkLabel(sidebar, text="SUBJECTS", font=font_section, fg_color="transparent", anchor="w")
section.pack(padx=14, pady=6,fill="x",)

#function for adding subject to the list of subjects in the sidebar

def add_subject():
    name = subject_entry. get()
    if name == "":
        return
    
    subjects.append(name)
    
    btn = ctk.CTkButton(sidebar, text=name,font=font_nav, fg_color="#0e0e16", anchor="w")
    btn.pack(padx=10, pady=2, fill="x")

    subject_entry.delete(0, "end")


# this is subject entry row

subject_row = ctk.CTkFrame(sidebar, fg_color="#0e0e16")
subject_row.pack(padx=10, pady=2, fill="x")


subject_entry = ctk.CTkEntry(subject_row, placeholder_text="Add subject...", font=font_nav)
subject_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))

add_btn = ctk.CTkButton(subject_row, text="+", width=30, font=font_nav, fg_color="#2a2a3d", hover_color="#2a2a3d", command=add_subject)
add_btn.pack(side="right")

#settings in sidebar 

settings_btn = ctk.CTkButton(sidebar, text="Settings", font=font_nav, fg_color="transparent", hover_color="#2a2a3d",anchor="w", command=lambda: show_page(settings_page))
settings_btn.pack( padx=10, pady=10, fill="x", side="bottom")


#dashboard_page (CTkFrame, fills remaining space) and its dashboard_pages (labels, stats, etc)


dashboard_page_outer = ctk.CTkFrame(app, fg_color="#12121a", corner_radius=0)
dashboard_page_outer.pack(side="left", fill="both", expand=True)

dashboard_page = ctk.CTkScrollableFrame(dashboard_page_outer, fg_color="#12121a")
tasks_page = ctk.CTkFrame(dashboard_page_outer, fg_color="#12121a")
timer_page = ctk.CTkFrame(dashboard_page_outer, fg_color="#12121a")
schedule_page = ctk.CTkFrame(dashboard_page_outer, fg_color="#12121a")
settings_page = ctk.CTkFrame(dashboard_page_outer, fg_color="#12121a")

dashboard_page.pack(fill="both", expand=True)

#My task UI

task_title = ctk.CTkLabel(tasks_page, text= "My Tasks", font= font_title, text_color="#e0e0f0")
task_title.pack(pady=(30,2), padx=30, anchor="nw")

task_subtitle= ctk.CTkLabel(tasks_page, text= "Manage all your study tasks", font= font_sub, text_color="#5a5a7a")
task_subtitle.pack(pady=(0,20), padx=30, anchor="nw")

pending_label = ctk.CTkLabel(tasks_page, text="Pending", font=font_section, text_color= "#5a5a7a")
pending_label.pack(padx=30, pady=(0,8), anchor= "w")

pending_task_frame = ctk.CTkFrame(tasks_page, fg_color="transparent")
pending_task_frame.pack(padx=30, pady=(0,20), fill="x")

completed_label = ctk.CTkLabel(tasks_page, text="COMPLETED", font=font_section, text_color="#5a5a7a")
completed_label.pack(padx=30, pady=(0,8), anchor="w")

completed_tasks_frame = ctk.CTkFrame(tasks_page, fg_color="transparent")
completed_tasks_frame.pack(padx=30, pady=(0, 20), fill="x")


#dashpage

page_title = ctk.CTkLabel(dashboard_page, text="Good morning! 👋", font=font_title)
page_title.pack(pady=(30,2), padx=30, anchor="nw")

sub_title = ctk.CTkLabel(dashboard_page , text="You have X tasks due today", font=font_sub, text_color="#5a5a7a")
sub_title.pack(pady=(0,20), padx=30, anchor="nw")

#stats frame and its dashboard_pages

stats_row = ctk.CTkFrame(dashboard_page, fg_color="transparent")
stats_row.pack(padx=30, pady=(0,10), fill="x")

# 1  tasks pending
stats1 = ctk.CTkFrame(stats_row, fg_color="#1a1a28", corner_radius=10)
stats1.pack(side="left", fill="both", expand=True, padx=5)
stats1_num = ctk.CTkLabel(stats1, text="0", font=font_stat, text_color="#a78bfa")
stats1_num.pack(pady=(12,0), padx=14, anchor="w")
ctk.CTkLabel(stats1, text="Tasks pending", font=font_section, text_color="#5a5a7a").pack(pady=(0,12), padx=14, anchor="w")

#2  completed today
stats2 = ctk.CTkFrame(stats_row, fg_color="#1a1a28", corner_radius=10)
stats2.pack(side="left", fill="both", expand=True, padx=5)
stats2_num = ctk.CTkLabel(stats2, text="0", font=font_stat, text_color="#34d399")
stats2_num.pack(pady=(12,0), padx=14, anchor="w")
ctk.CTkLabel(stats2, text="Completed today", font=font_section, text_color="#5a5a7a").pack(pady=(0,12), padx=14, anchor="w")

#3  study time
stats3 = ctk.CTkFrame(stats_row, fg_color="#1a1a28", corner_radius=10)
stats3.pack(side="left", fill="both", expand=True, padx=5)
stats3_num = ctk.CTkLabel(stats3, text="0h 0m", font=font_stat, text_color="#fbbf24")
stats3_num.pack(pady=(12,0), padx=14, anchor="w")
ctk.CTkLabel(stats3, text="Time spent today", font=font_section, text_color="#5a5a7a").pack(pady=(0,12), padx=14, anchor="w")

       

#Timer frame and its dashboard_pages

timer_bar = ctk.CTkFrame(dashboard_page, fg_color="#1a1a28", corner_radius=10)
timer_bar.pack(padx=30, pady=10, fill="x")

#left

timer_left = ctk.CTkFrame(timer_bar, fg_color="transparent")
timer_left.pack(side="left", padx=14, pady=14)

timer_label =ctk.CTkLabel(timer_left, text="25:00", font=font_timer, text_color="#a78bfa")
timer_label.pack(anchor="w")
ctk.CTkLabel(timer_left, text="Pomodoro Timer", font=font_section, text_color="#5a5a7a").pack(anchor="w")

#right

start_btn = ctk.CTkButton(timer_bar, text="▶ Start session", fg_color="#2a1a4a",text_color="#a78bfa", hover_color="#3a2a5a", font=font_nav, command= start_timer)
start_btn.pack(side="right", padx=14, pady=14)

#BUTTON FOR ADDING TASKS

add_task_btn = ctk.CTkButton(dashboard_page, text="+ Add Task", fg_color="#2a1a4a", hover_color="#3a2a5a", text_color="#a78bfa", font=font_nav, command=open_add_task)
add_task_btn.pack(padx=30, pady=(0,10), anchor="ne")

#Task section

tasks_label = ctk.CTkLabel(dashboard_page, text="TODAY'S TASKS", font=font_section, text_color="#5a5a7a")
tasks_label.pack(padx=30, pady=(10,5), anchor="w")

#scroallable frame for tasks

task_frame = ctk.CTkFrame(dashboard_page, fg_color ="transparent", height=10)
task_frame.pack(padx=30, pady=(0,10), fill="x")

#Subject label and its dashboard_pages hehehe

subject_label = ctk.CTkLabel(dashboard_page, text="SUBJECTS", font=font_section, text_color="#5a5a7a", anchor="w")
subject_label.pack(padx=30, pady=(10,5), fill="x")

subject_row= ctk.CTkFrame(dashboard_page, fg_color="transparent")
subject_row.pack(padx=30, pady=(0,10), fill="x")

#subject card 1
subj1 = ctk.CTkFrame(subject_row, fg_color="#1a1a28", corner_radius=10)
subj1.pack(side="left", fill="both", expand=True, padx=5)
ctk.CTkLabel(subj1, text="Biology", font=font_nav, text_color="#c0c0d8").pack(pady=(12,4), padx=12, anchor="w")
ctk.CTkProgressBar(subj1,  height=6, progress_color="#34d399").pack(pady=(0,4), padx=12, fill="x")
ctk.CTkLabel(subj1, text="3 / 5 tasks done", font=font_section, text_color="#44445a").pack(pady=(0,12), padx=12, anchor="w")

#subject card 2

subj2 = ctk.CTkFrame(subject_row, fg_color="#1a1a28", corner_radius=10)
subj2.pack(side="left", fill="both", expand=True, padx=5)
ctk.CTkLabel(subj2, text="Math", font=font_nav, text_color="#c0c0d8").pack(pady=(12,4), padx=12, anchor="w")
ctk.CTkProgressBar(subj2,  height=6, progress_color="#818cf8").pack(pady=(0,4), padx=12, fill="x")
ctk.CTkLabel(subj2, text="2 / 6 tasks done", font=font_section, text_color="#44445a").pack(pady=(0,12), padx=12, anchor="w")

#subject card 3

subj3 = ctk.CTkFrame(subject_row, fg_color="#1a1a28", corner_radius=10)
subj3.pack(side="left", fill="both", expand=True, padx=5)
ctk.CTkLabel(subj3, text="History", font=font_nav, text_color="#c0c0d8").pack(pady=(12,4), padx=12, anchor="w")
ctk.CTkProgressBar(subj3,  height=6, progress_color="#f87171").pack(pady=(0,4), padx=12, fill="x")
ctk.CTkLabel(subj3, text="4 / 5 tasks done",font=font_section, text_color="#44445a").pack(pady=(0,12), padx=12, anchor="w")

#function for greeting based on time of day

def greeting():
    hour = datetime.datetime.now().hour
    if hour < 12:
        greet = "Good morning 👋"
    elif hour < 17:
        greet = "Good afternoon 👋" 
    else:
        greet = "Good evening 👋"

    if user_name:
        great += f", {user_name}!"
    else:
        greet += "!"

    page_title.configure(text=greet)
    app.after(60000, greeting)          #update greeting every 60 seconds


#task and add task functions will go here

#update task list and refresh the dashboard and my tasks page

def update_task_list():
    pending_tasks = len([task for task in tasks if not task["completed"]])
    completed_tasks = len([task for task in tasks if task["completed"]])
    today_tasks = len([task for task in tasks if task["due"] == "Today" and not task ["completed"]])

    stats1_num.configure(text=str(pending_tasks))
    stats2_num.configure(text=str(completed_tasks))
    sub_title.configure(text=f"You have {today_tasks} tasks due today")

def add_task(task_name, subject, due):
    task = {"name": task_name, "subject": subject, "due": due, "completed": False}
    tasks.append(task)
    refresh_task()

    print(tasks)

  
#refresh

def refresh_task():
    for widget in task_frame.winfo_children():    # clear dashboard task area
        widget.destroy()

    for widget in pending_task_frame.winfo_children():   # clear My Tasks pending area
        widget.destroy()

    for widget in completed_tasks_frame.winfo_children():    # clear My Tasks completed area
        widget.destroy()   

    pending_tasks = []
    completed_tasks = []

    for task in tasks:
        if task["completed"]:
            completed_tasks.append(task)
        else: 
            pending_tasks.append(task)

    if len(tasks) == 0:
        empty_label = ctk.CTkLabel(task_frame, text= "NO text yet. Add your first task!", font= font_sub, text_color="#5a5a7a")
        empty_label.pack(pady=10, anchor="w")
    else:
        for task in tasks:
            create_task_card(task, task_frame, show_actions= False)

    # My Tasks pending section

    if len(pending_tasks) == 0:
        empty_pending = ctk.CTkLabel(pending_task_frame, text= "No pending task", font= font_sub, text_color="#5a5a7a")
        empty_pending.pack(pady=10, anchor="w")
    else:
        for task in pending_tasks:
            create_task_card(task, pending_task_frame, show_actions= True)

    # My Tasks completed section

    if len(completed_tasks) == 0:
        empty_completed = ctk.CTkLabel(completed_tasks_frame, text= "No more completed task", font=font_sub, text_color="#5a5a7a")
        empty_completed.pack(pady=10, anchor="w")

    else:
        for task in completed_tasks:
            create_task_card(task, completed_tasks_frame, show_actions= True)
    

#task card

def create_task_card(task, parent, show_actions= False):
    task_row = ctk.CTkFrame(parent, fg_color="#1a1a28", corner_radius=8)
    task_row.pack(pady=3, fill="x")

    is_done =task["completed"]
    dot_color = "#44445a" if is_done else "#a78bfa"
    name_color = "#44445a" if is_done else "#c0c0d8"
    due_text = "Done" if is_done else task["due"]

    dot =ctk.CTkLabel(task_row, text= "●", text_color= dot_color, width= 20)
    dot.pack(side="left", padx=(10,0), pady=10)

    tasks_label = ctk.CTkLabel(task_row, text=task["name"], font= font_nav, text_color= name_color)
    tasks_label.pack(side="left", padx=10, pady=10)

    if show_actions:
        delete_btn = ctk.CTkButton(task_row, text="✕", width=30, fg_color="transparent", text_color="#f87171", hover_color="#2a1a1a", font=font_section, command=lambda: delete_task(task))
        delete_btn.pack(side="right", padx=(0,15), pady=5 )

    if not is_done:   
        complete_btn = ctk.CTkButton(task_row, text="✓ Done", width=30, fg_color="transparent", text_color="#34d399",  hover_color="#1a2a1a", font= font_section, command=lambda: complete_task(task))
        complete_btn.pack(side="right", padx=(0,5), pady=5)
  
    due= task["due"]
    due_color=("#fbbf24" if due == "Today" else "#f87171" if due == "Overdue" else "#5a5a7a")
    due_label= ctk.CTkLabel(task_row, text=due_text, font= font_section, text_color=due_color)
    due_label.pack(side="right", padx=(0,10), pady=10)

    tag = ctk.CTkLabel(task_row, text=task["subject"], font=font_section, text_color="#818cf8", fg_color="#1a1a2e", corner_radius=6)
    tag.pack(side="right", padx=10, pady=10)
    

def complete_task(task):
    task["completed"] = True
    refresh_task()

def delete_task(task):
    tasks.remove(task)
    refresh_task()

# Study Timer page UI

timer_page_title = ctk.CTkLabel(timer_page, text= "Study Timer", font= font_title, text_color= "#e0e0f0")
timer_page_title.pack(pady=(30,2), padx=30, anchor="nw")

timer_page_sub = ctk.CTkLabel(timer_page, text= "Promodoro Technique 25 min focus session", font=font_sub, text_color="#5a5a7a")
timer_page_sub.pack(pady=(0,30), padx=30, anchor="nw")

# big timer display

timer_big =ctk.CTkLabel(timer_page, text= "25:00", font=ctk.CTkFont(family="Tahoma", size=64, weight="bold"), text_color="#a78bfa")
timer_big.pack(pady=(20,4))

timer_session_label = ctk.CTkLabel(timer_page, text="Session 1 of 4", font= font_sub, text_color="#5a5a7a")
timer_session_label.pack(pady=(0,20))

# buttons row

btn_row = ctk.CTkFrame(timer_page, fg_color= "transparent")
btn_row.pack(pady=(0,30))

start_btn2 = ctk.CTkButton(btn_row, text= "▶ Start session", fg_color= "#2a1a4a", text_color= "#a78bfa", hover_color= "#3a2a5a", font= font_nav, command= start_timer)
start_btn2.pack(side="left", padx=5)

reset_btn= ctk.CTkButton(btn_row, text="↺ Reset", fg_color="#1a1a28", text_color= "#9090b0", hover_color= "#2a2a3d", border_width= 1, font= font_nav, command= reset_timer)
reset_btn.pack(side="left", padx=5)

# mini stats

stats_mini_row = ctk.CTkFrame(timer_page, fg_color="transparent")
stats_mini_row.pack(padx=30, fill="x")

s1 = ctk.CTkFrame(stats_mini_row, fg_color= "#1a1a28", corner_radius= 10)
s1.pack(side="left", expand=True, fill="both", padx=5)
ctk.CTkLabel(s1, text= "0", font= font_stat, text_color= "#a78bfa").pack(pady= (12,0))
ctk.CTkLabel(s1, text="Session Today", font= font_section, text_color="#5a5a7a").pack(pady=(0,12))

s2 = ctk.CTkFrame(stats_mini_row, fg_color= "#1a1a28", corner_radius=10)
s2.pack(side="left", expand= True, fill="both", padx=5)
ctk.CTkLabel(s2, text= "0h 0m", font= font_stat, text_color="#34d399").pack(pady=(12,0))
ctk.CTkLabel(s2, text="Study time", font= font_section, text_color="#5a5a7a").pack(pady=(0,12))

s3 = ctk.CTkFrame(stats_mini_row, fg_color="#1a1a28", corner_radius=10)
s3.pack(side="left", expand= True, fill="both", padx=5)
ctk.CTkLabel(s3, text="5 min", font=font_stat, text_color="#fbbf24").pack(pady=(12,0))
ctk.CTkLabel(s3, text="Break Time", font= font_section, text_color="#5a5a7a").pack(pady=(0,12))

#Settings UI page

settings_title = ctk.CTkLabel(settings_page, text= "Settings", font= font_title, text_color="#e0e0f0")
settings_title.pack(pady=(30,2), padx=30, anchor="nw")

setting_sub= ctk.CTkLabel(settings_page, text= "Personslize your Bakame experience", font= font_sub, text_color="#e0e0f0")
setting_sub.pack(pady=(0,20), padx=30, anchor="nw")

#name input

name_frame = ctk.CTkFrame(settings_page, fg_color="#1a1a28", corner_radius=10)
name_frame.pack(padx=30, pady=(0,10), fill="x")

ctk.CTkLabel(name_frame, text= "Your name", font= font_section, text_color="#5a5a7a").pack(anchor="w", padx=16, pady=(14,4))
name_entry = ctk.CTkEntry(name_frame, placeholder_text="Enter yor name ...", font= font_nav)
name_entry.pack(fill="x", padx=16, pady=(0,14))

#appearance

appear_frame = ctk.CTkFrame(settings_page, fg_color="#1a1a28", corner_radius=10)
appear_frame.pack(padx=30, pady=(0,10), fill="x")

ctk.CTkLabel(appear_frame, text="Appearance", font= font_section, text_color="#5a5a7a").pack(anchor="w", padx=16, pady=(14,4))

appear_var = ctk.StringVar(value="System")
appear_row = ctk.CTkFrame(appear_frame, fg_color="transparent")
appear_row.pack(fill="x", padx=16, pady=(0,14))

for opt in ["System", "Dark", "Light"]:
    ctk.CTkButton(appear_row, text=opt, font= font_nav, fg_color="#2a1a4a" if opt == "System" else "#12121a", text_color= "#a78bfa" if opt == "System" else "#9090b0", hover_color="#3a2a5a", command=lambda o=opt: ctk.set_appearance_mode(o.lower())).pack(side="left", padx=4)


#timer duration

timer_frame = ctk.CTkFrame(settings_page, fg_color="#1a1a28", corner_radius=10)
timer_frame.pack(padx=30, pady=(0,10), fill="x")

ctk.CTkLabel(timer_frame, text="Timer duration", font= font_section, text_color="#5a5a7a").pack(anchor="w", padx=16, pady=(14,4))

timer_dur_row = ctk.CTkFrame(timer_frame, fg_color="transparent")
timer_dur_row.pack(fill="x", padx=16, pady=(0,14))

def set_duration(minutes):
    global timer_seconds
    timer_seconds = minutes * 60
    timer_label.configure(text=f"{minutes:02d}:00")
    timer_big.configure(text=f"{minutes:02d}:00")

for opt, mins in [("25 min", 25),("50 min", 50)]:
    ctk.CTkButton(timer_dur_row, text= opt, font= font_nav, fg_color="#2a1a4a" if opt == "25 min" else "#12121a", text_color= "#a78bfa" if opt == "25 min" else "#9090b0", hover_color="#3a2a5a", command=lambda m=mins: set_duration(m)).pack(side="left", padx=4)

#save button

def save_setting():
    name = name_entry.get()
    if name:
        page_title.configure(text=f"Good evening, {name}!")

save_btn = ctk.CTkButton(settings_page, text="Save Setting", fg_color="#2a1a4a", text_color="#a78bfa", hover_color="#3a2a5a", font= font_nav, command=save_setting)
save_btn.pack(padx=30, pady=20, fill="x")









greeting() 
app.mainloop()