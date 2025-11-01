import streamlit as st
import math

# --- Streamlit Page Config ---
st.set_page_config(page_title="Scientific Calculator", page_icon="🧮", layout="centered")

st.markdown("<h1 style='text-align: center;'>🧮 Scientific Calculator (Casio fx-991 style)</h1>", unsafe_allow_html=True)

# --- Input Display ---
expression = st.text_input("Enter Expression", "", placeholder="e.g. sin(30) + log(10) * sqrt(9)")

# --- Calculator Buttons Layout ---
buttons = [
    ["7", "8", "9", "/", "sin", "cos", "tan"],
    ["4", "5", "6", "*", "log", "ln", "sqrt"],
    ["1", "2", "3", "-", "π", "e", "^"],
    ["0", ".", "(", ")", "+", "C", "="],
]

# --- Create Button Grid ---
cols = st.columns(len(buttons[0]))
if 'current_expr' not in st.session_state:
    st.session_state.current_expr = ""

def append_to_expression(symbol):
    st.session_state.current_expr += symbol

def clear_expression():
    st.session_state.current_expr = ""

def evaluate_expression():
    expr = st.session_state.current_expr
    expr = expr.replace("^", "**")
    expr = expr.replace("π", str(math.pi))
    expr = expr.replace("e", str(math.e))
    expr = expr.replace("sin", "math.sin(math.radians")
    expr = expr.replace("cos", "math.cos(math.radians")
    expr = expr.replace("tan", "math.tan(math.radians")
    expr = expr.replace("log", "math.log10")
    expr = expr.replace("ln", "math.log")
    expr = expr.replace("sqrt", "math.sqrt")
    
    # Fix parentheses for trig functions
    expr = expr.replace("math.sin(math.radians", "math.sin(math.radians(")
    expr = expr.replace("math.cos(math.radians", "math.cos(math.radians(")
    expr = expr.replace("math.tan(math.radians", "math.tan(math.radians(")

    try:
        result = eval(expr)
        st.session_state.current_expr = str(result)
    except Exception:
        st.error("Invalid Expression")

# --- Display Buttons ---
for row in buttons:
    cols = st.columns(len(row))
    for i, symbol in enumerate(row):
        with cols[i]:
            if st.button(symbol):
                if symbol == "=":
                    evaluate_expression()
                elif symbol == "C":
                    clear_expression()
                else:
                    append_to_expression(symbol)

# --- Display current expression ---
st.text_input("Calculation:", value=st.session_state.current_expr, key="display", disabled=True)

st.markdown("---")
st.caption("Casio fx-991 style calculator built with ❤️ using [Streamlit](https://streamlit.io/) and Python 🐍")
