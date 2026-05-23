import panel as pn
from param import output

pn.extension()

#Create a button widget
button = pn.widgets.Button(
    name="Submit",
    button_type="primary"
)

#Text area for output
output = pn.pane.Markdown("Waiting for your introduction...")

#Text Event
def on_submit(event):
    if name_input.value.strip():
        output.object = f"Hello, {name_input.value}!"
    else:
        output.object = "Please enter your name."
        
button.on_click(on_submit)

# #Button Click Event
# def on_button_click(event):
#     output.object = "Button clicked!"
    
# button.on_click(on_button_click)

#Text Imput widget
name_input = pn.widgets.TextInput(
    name="Whats your name?",
    placeholder="Type your name here..."
)

#Page layout
app = pn.Column(
    "# Hello, Panel!",
    "This is a simple Panel app.",
    "Click the button below:",
    name_input,
    button,
    output
)

app.servable()