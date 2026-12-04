from bakery import assert_equal
from drafter import *
from dataclasses import dataclass



hide_debug_information()
set_website_title("EGG Design Process")
set_website_framed(False)
set_website_style("simple")
add_website_css("""
#drafter-body-- {
    background-color: #F7F3E8;
    color: #354B38;
    font-family: Arial, sans-serif;
}
#drafter-body-- h1 {
    color: #354B38;
    font-family: Georgia, serif;
    text-align: center;
}
#drafter-body-- h2 {
    color: #526B50;
}
#drafter-body-- p {
    color: #354B38;
    font-size: 16px;
    line-height: 1.6;
}
#drafter-body-- button {
    background: #526B50;
    color: white;
    border: 2px solid #526B50;
    border-radius: 8px;
    padding: 10px 18px;
    font-size: 15px;
}
#drafter-body-- button:hover {
    background: #D6A85F;
    border-color: #D6A85F;
    color: #354B38;
}
#drafter-body-- input,
#drafter-body-- textarea,
#drafter-body-- select {
    background-color: white;
    color: #354B38;
    border: 1px solid #A5B69B;
    border-radius: 6px;
    padding: 8px;
}
""")

set_site_information(
    author='Madeline Bovard',
    description='This website is supposed to help EGGG students work through design processes',
    sources=[],
    planning=[
        "Copy of CS1 Final Project 1: Design",
        "Copy of CS1 Final Project 0: Pick a Problem"
    ],
    links=[]
)
@dataclass
class DesignTask:
    task_title: str
    task_description: str
    task_layer: str
    completed: bool

@dataclass
class State:
    project_name: str
    project_goal: str
    task: list[DesignTask]
    notes: list[str]
    

@route
def index(state: State)-> Page:
    return Page(state,[
        Header("Engineering Design Organizer"),
        Text("Welcome to Your Design Organizer!"),
        Button("My Project", project_input_page),
        Button("View Tasks", tasks_page),
        Button("View Notes", notes_page),
        Button("Design Layers", layers_page)
    ])
@route
def tasks_page(state: State) -> Page:
    content = [
        Header("My Project Tasks"),
        Button("Add New Task", task_input_page),
        ]
    for task_number, task in enumerate(state.task):
        content.append(Header(task.task_title))
        content.append(Text(task.task_description))
        content.append(Text("Layer: " + task.task_layer))
        
        if task.completed:
            content.append(Text("Completed"))
        else:
            content.append(Text("Not Completed"))
            content.append(
                Button("Mark Complete",
                        complete_task,
                        [Argument("task_index", task_number)])
            )
    content.append(Button("Home", index))
    return Page(state, content)
    
@route
def add_task(state: State, title: str, description: str, layer: str)-> Page:
    if title != "":
        new_task = DesignTask(
            title,
            description,
            layer,
            False
        )
        state.task.append(new_task)
        
    return tasks_page(state)

@route
def complete_task(state: State, task_index: int) -> Page:
    state.task[task_index].completed = True
    return tasks_page(state)

@route
def add_note(state: State, note: str)-> Page:
    if note != "":
        state.notes.append(note)
    return notes_page(state)

@route
def project_page(state: State)-> Page:
    return Page(state, [
        Header("My Project"),
        Text("Project Name: " + state.project_name),
        Text("Project Goal: " + state.project_goal),
        Button("Edit project", project_input_page),
        Button("Home", index)
    ])

@route
def project_input_page(state: State)-> Page:
    return Page(state, [
        Header("Set Up Your Project"),
        Text("Enter Your project Information Below"),
        TextBox("project_name", "Project Name"),
        TextArea("project_goal", "Project Goal"),
        Button("Save project", save_project)
    ])

@route
def save_project(state: State, project_name: str, project_goal: str) -> Page:
    state.project_name = project_name
    state.project_goal = project_goal
    return project_page(state)
                     

@route
def layers_page(state: State)-> Page:
    return Page(state, [
        Header("Design process Layers"),
        Header("1. Identify Problem"),
        Text("Understand the problem you are trying to solve. Think about who is experiencing the problem, why it needs to be solved, and what the main goal of your project is."),
        Text("Questions to consider: 1. What is the problem or need? 2. Who does this problem effect? 3. Why is it important?"),
        Header("2. Research"),
        Text("Learn from prior research, existing materials, user evaluations. Identify constarints and metrics you need to meet based on research"),
        Text("Questions to consider: 1. Who is my target audience? 2. What is the life-cycle of this product? 3. Where might a product like this already exist?"),
        Header("3. Design"),
        Text("Spend time generating as many ideas as possible without worrying about perfection, using techniques such as, sketching, mind mapping, or rapid prototyping. Then Choose the Design that best mits with your metrics."),
        Text("Questions to consider: 1. Which idea is most effective? 2. What materials will I need? 3. What changes can i make?"),
        Header("4. prototype"),
        Text("A prototype is an early model or version of your design. Build or create a sample of your solution so you can see how it works in real life."),
        Text("Questions to consider: 1. Does my prototype work? 2. Could this be more efficient? 3. Is there any unnecessary pieces?"),
        Header("5. Evaluate"),
        Text("Evaluate your design by testing it and deciding whether it successfully solves the original problem. Identify what worked well and what could be improved. You may need to return to an earlier step and make changes."),
        Text("Questions to consider: 1. Did I solve the original problem? 2. Does this solution alligh with my research? 3. Where could I improve?"),
        Button("Home", index)
    ])

@route
def notes_page(state:State) ->Page:
    content = [
        Header("My Project Notes"),
        Button("Add New Note", note_input_page)
    ]
    for note_number, note in enumerate(state.notes):
        content.append(Text(note))
        content.append(
            Button("Delete Note",
                   delete_note,
                   [Argument("note_index", note_number)])
        )
    content.append(Button("Home", index))
    return Page(state, content)

@route
def delete_note(state: State, note_index: int)-> Page:
    state.notes.pop(note_index)
    return notes_page(state)

@route
def task_input_page(state: State) -> Page:
    return Page(state, [
        Header("Add a New Task"),
        TextBox("title", "Task Title"),
        TextArea("description", "Task Description"),
        SelectBox("layer",
                  ["Identify Problem", "Research",
                   "Design", "prototype",
                   "Evaluate"],
                 "Identify Problem"),
        Button("Save Task", add_task)
    ])

@route
def note_input_page(state: State) -> Page:
    return Page(state, [
        Header("Add a Note"),
        TextArea("note", "Enter your note"),
        Button("Save Note", add_note)
    ])

initial_state = State(
    project_name = "",
    project_goal = "",
    task = [],
    notes = []
)

start_server(initial_state)
    
    
