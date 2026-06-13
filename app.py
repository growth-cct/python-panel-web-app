#https://panel.holoviz.org/getting_started/index.html

import panel as pn
from param import output
from datetime import date

pn.extension()

# #Username input widget
# username_input = pn.widgets.TextInput(
#     name="Username",
#     placeholder="Enter your username here..."
# )

# #Password input widget
# password_input = pn.widgets.PasswordInput(
#     name="Password",
#     placeholder="Enter your password here..."
# )

# #Login button widget
# login_button = pn.widgets.Button(
#     name="Login",
#     button_type="primary"
# )

# #Login output area
# login_output = pn.pane.Markdown("Please enter your username and password.")
# #Login function
# def on_login_click(event):
#     username = username_input.value.strip()
#     password = password_input.value.strip()
    
#     if username == 'admin' and password == 'admin':
#         login_output.object = f"Welcome, {username}! You have successfully logged in."
#     else:
#         login_output.object = "Please enter correct username and password to log in."
# login_button.on_click(on_login_click)

# #Create a button widget
# button = pn.widgets.Button(
#     name="Submit",
#     button_type="primary"
# )
# # button.on_click(on_submit)

# #Define colors mapping to button types
# color_mapping = {
#     'Red': 'danger',
#     'Green': 'success',
#     'Blue': 'primary',
#     'Yellow': 'warning',
# }

# #Radio button group
# favorite_color = pn.widgets.RadioButtonGroup(
#     name = "Choose your Favorite Color",
#     options = list(color_mapping.keys()),
#     button_type = "default"
# )
    
# #Output area for favorite color selection
# favorite_color_output = pn.pane.Markdown("Selected favorite color will change the button color!")

# #Callback function to update button color based on selected favorite color
# def change_button_color(event):
#     selected_color = favorite_color.value
#     #Update button type for all buttons
#     favorite_color.button_type = color_mapping[selected_color]
#     favorite_color_output.object = f"You selected: {selected_color}!"

# #MultSelect widget
# favorite_fruits = pn.widgets.MultiSelect(
#     name="Select your favorite fruits",
#     options=["Apple", "Banana", "Cherry", "Strawberry", "Pineapple"],
#     size=6
# )

# #MultiSelect output area
# favorite_fruits_output = pn.pane.Markdown("Your selected fruits will appear here.")

# #Update output based on MultiSelect selection
# def update_favorite_fruits_output(event):
#     selected_fruits = favorite_fruits.value
#     if selected_fruits:
#         favorite_fruits_output.object = f"You selected the following fruits: {', '.join(selected_fruits)}."
#     else:
#         favorite_fruits_output.object = "Please select at least one fruit."

# #Dropdown widget
# color_selector = pn.widgets.Select(
#     name="Choose favorite color",
#     options=["Red", "Green", "Blue","Purple","Yellow"],
#     value="Blue"
# )   

# #Output area for dropdowncolor selection
# color_output = pn.pane.Markdown("Your favorite color will appear here.")
# #Update color output based on dropdown selection
# def update_color_output(event):
#     color_output.object = f"Your favorite color is: {color_selector.value}."
# #Watch the dropdown widget for changes
# color_selector.param.watch(update_color_output, 'value')

# #Text area for output
# output = pn.pane.Markdown("Waiting for your introduction and number selection...")

# #Update output based on text input and slider value
# def update_output(event):
#     name = name_input.value.strip()
#     value = value_slider.value
    
#     if name:
#         output.object = f"Hello, {name}! You selected the value: {value}."
#     else:
#         output.object = f"You selected the value: {value}. Please enter your name."
    

# # #Text Event
# # def on_submit(event):
# #     if name_input.value.strip():
# #         output.object = f"Hello, {name_input.value}!"
# #     else:
# #         output.object = "Please enter your name."

# # #Button Click Event
# # def on_button_click(event):
# #     output.object = "Button clicked!"
    
# # button.on_click(on_button_click)

# #Text Imput widget
# name_input = pn.widgets.TextInput(
#     name="Whats your name?",
#     placeholder="Type your name here..."
# )

# #Slider widget, choosing a value
# value_slider = pn.widgets.IntSlider(
#     name="Choose a value",
#     start=0,
#     end=100,
#     step=1,
#     value=50,
#     bar_color="blue"
# )



# #Checkbox widget
# newsletter_checkbox = pn.widgets.Checkbox(
#     name="Subscribe to newsletter", 
#     value=False
# )

# dark_mode_toggle = pn.widgets.Toggle(
#     name="Dark Mode",
#     value=False,
#     button_type="primary"
# )

# #Output area for checkbox and toggle
# checkbox_toggle_output = pn.pane.Markdown("Make your selections to see the results.")

# #Update output based on checkbox and toggle selections
# def update_checkbox_toggle_output(event):
#     newsletter = newsletter_checkbox.value
#     dark_mode = dark_mode_toggle.value

#     message = "Your selections:\n\n"
#     if newsletter:
#         message += "- Subscribed to newsletter\n"
#     else:
#         message += "- Not subscribed to newsletter\n"
        
#     if dark_mode:
#         message += "- Dark mode enabled"
#     else:
#         message += "- Dark mode disabled"
        
#     checkbox_toggle_output.object = message

# #Text Area widget (Could be used for multi-line input)
# text_area = pn.widgets.TextAreaInput(
#     name="Multi-line Text Input",
#     placeholder="Type multiple lines of text here...",
#     height=200
# )

# #Output area for text area input
# text_area_output = pn.pane.Markdown("Your multi-line input will appear here.")

# #Text area input event
# def text_area_submit(event):
#     text = text_area.value.strip()
    
#     if text:
#         text_area_output.object = f"You entered:\n\n{text}"
#     else:
#         text_area_output.object = "Please enter some text."

# button.on_click(text_area_submit)

# #Date picker widget
# birth_date = pn.widgets.DatePicker(
#     name="Select your birth date",
# )

# selected_date_output = pn.pane.Markdown("No date selected yet.")
# age_output = pn.pane.Markdown("Age will appear here.")

# #Callback function
# def calculate_age(event):
#     selected_date = birth_date.value
    
#     if not selected_date:
#         selected_date_output.object = "Please select a date."
#         age_output.object = "Age will appear here."
#         return
    
#     today = date.today()
#     total_days =  (today - selected_date).days
    
#     years = total_days // 365
#     remaining_days = total_days % 365
    
#     selected_date_output.object = f"You selected: **{selected_date}**"
#     age_output.object = f"You are approximately **{years} years and {remaining_days} days** old."
    
# #Watch the date picker for changes
# birth_date.param.watch(calculate_age, 'value')

# #Watch the favorite color radio button for changes
# favorite_color.param.watch(change_button_color, 'value')

# #Watch the MultiSelect widget for changes
# favorite_fruits.param.watch(update_favorite_fruits_output, 'value')

# #Watch both text and slider widgets
# name_input.param.watch(update_output, 'value')
# value_slider.param.watch(update_output, 'value')

# #Watch checkbox and toggle widgets
# newsletter_checkbox.param.watch(update_checkbox_toggle_output, 'value')
# dark_mode_toggle.param.watch(update_checkbox_toggle_output, 'value')


#File upload widget
file_input = pn.widgets.FileInput(
    name="Upload a file",
    accept=".txt"
)

#Text editor widget
text_editor = pn.widgets.TextAreaInput(
    name="Text Editor",
    rows=10
)

#Download button widget
download_button = pn.widgets.FileDownload(
    name="Download Text",
    button_type="primary"
)
    
#Output area for file content
status_output = pn.pane.Markdown("Upload a text file to see its content here.")

#Read file content and display in text editor
def load_file(event):
    if file_input.value:
        content = file_input.value.decode('utf-8')
        text_editor.value = content
        status_output.object = "File loaded successfully!"

file_input.param.watch(load_file, 'value')

#Download function
def download_text(event):
    modified_content = text_editor.value
    with open ("modified_file.txt", "w", encoding="utf-8") as f:
        f.write(modified_content)
        
    status_output.object = "Text downloaded successfully as modified_text.txt!"
    
download_button.on_click(download_text)

#Page layout
app = pn.Column(
    # "Login Form",
    # username_input,
    # password_input,
    # login_button,
    # login_output,
    # "# Hello, Panel!",
    # "This is a simple Panel app.",
    # favorite_color,
    # favorite_color_output,
    # favorite_fruits,
    # favorite_fruits_output,
    # color_selector,
    # color_output,
    # "Click the button below:",
    # name_input,
    # text_area, 
    # button,
    # text_area_output,
    # value_slider,
    # "Checkbox and Toggle:",
    # newsletter_checkbox,
    # dark_mode_toggle,
    # checkbox_toggle_output,
    # birth_date,
    # pn.Row(
    #     selected_date_output,
    #     age_output
    # )
    "Text Editor",
    file_input,
    text_editor,
    download_button,
    status_output,
    # output
)

app.servable()