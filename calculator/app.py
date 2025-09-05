import customtkinter
import math
from tokenizer import Tokenizer
from evaluator import Evaluator

# Set the appearance mode and default color theme
customtkinter.set_appearance_mode("System")  # Modes: "System", "Dark", "Light"
customtkinter.set_default_color_theme("green")  # Themes: "blue", "green", "dark-blue"

class App(customtkinter.CTk):
    """
    Main application class for the GUI Scientific Calculator.
    """
    def __init__(self):
        super().__init__()

        # Configure window
        self.title("Scientific Calculator")
        self.geometry("340x450")
        self.resizable(False, False)

        # Main expression string
        self.expression = ""
        self.result_displayed = False
        
        # Display frame and entry
        self.display_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        self.display_frame.pack(padx=10, pady=(20, 10), fill="x")

        self.display = customtkinter.CTkEntry(
            self.display_frame,
            placeholder_text="0",
            font=("Arial", 24),
            justify='right',
            width=300,
            height=60,
            corner_radius=10,
            border_width=2,
            border_color="#3498DB"
        )
        self.display.pack(fill="x")

        # Buttons frame
        self.buttons_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        self.buttons_frame.pack(padx=10, pady=10, expand=True, fill="both")
        self.buttons_frame.columnconfigure((0, 1, 2, 3), weight=1)
        self.buttons_frame.rowconfigure((0, 1, 2, 3, 4, 5, 6), weight=1)

        # Button layout
        buttons = [
            'C', '(', ')', '/',
            'sin', 'cos', 'tan', '*',
            '7', '8', '9', '-',
            '4', '5', '6', '+',
            '1', '2', '3', '^',
            '0', '.', 'sqrt', '=',
            'log'
        ]

        row = 0
        col = 0
        for btn_text in buttons:
            if btn_text == 'log':
                btn = customtkinter.CTkButton(self.buttons_frame, text=btn_text, command=lambda text=btn_text: self.on_button_click(text))
                btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
                break # Exit loop after placing the log button
                
            if btn_text == 'C':
                command = self.on_clear_click
                fg_color = "#E74C3C"  # Red
                hover_color = "#C0392B"
            elif btn_text == '=':
                command = self.on_equals_click
                fg_color = "#2ECC71"  # Green
                hover_color = "#27AE60"
            elif btn_text in ['+', '-', '*', '/', '^']:
                command = lambda text=btn_text: self.on_button_click(text)
                fg_color = "#3498DB"  # Blue
                hover_color = "#2980B9"
            elif btn_text in ['sin', 'cos', 'tan', 'sqrt']:
                command = lambda text=btn_text: self.on_function_click(text)
                fg_color = "#9B59B6"  # Purple
                hover_color = "#8E44AD"
            else:
                command = lambda text=btn_text: self.on_button_click(text)
                fg_color = "#7F8C8D" # Gray
                hover_color = "#95A5A6"
            
            btn = customtkinter.CTkButton(
                self.buttons_frame,
                text=btn_text,
                command=command,
                font=("Arial", 18),
                corner_radius=10,
                fg_color=fg_color,
                hover_color=hover_color
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
            
            col += 1
            if col > 3:
                col = 0
                row += 1

    def on_button_click(self, char):
        """
        Handles button clicks for numbers, operators, and parentheses.
        """
        if self.result_displayed:
            self.expression = ""
            self.result_displayed = False
        
        self.expression += char
        self.display.delete(0, "end")
        self.display.insert("end", self.expression)

    def on_function_click(self, func):
        """
        Handles clicks for scientific functions.
        """
        if self.result_displayed:
            self.expression = ""
            self.result_displayed = False

        self.expression += f"{func}("
        self.display.delete(0, "end")
        self.display.insert("end", self.expression)

    def on_equals_click(self):
        """
        Handles the equals button click to evaluate the expression.
        """
        try:
            evaluator = Evaluator(self.expression)
            result = evaluator.evaluate()
            self.display.delete(0, "end")
            self.display.insert("end", str(result))
            self.expression = str(result)
            self.result_displayed = True
        except Exception as e:
            self.display.delete(0, "end")
            self.display.insert("end", "Error")
            self.expression = ""
            self.result_displayed = False

    def on_clear_click(self):
        """
        Clears the display and resets the expression.
        """
        self.expression = ""
        self.display.delete(0, "end")
        self.display.insert("end", "0")
        self.result_displayed = False

if __name__ == "__main__":
    app = App()
    app.mainloop()
