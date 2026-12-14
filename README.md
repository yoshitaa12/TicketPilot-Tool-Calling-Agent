# TicketPilot – Order Support Agent

A beginner-friendly tool-calling LLM application built using Python and Google Gemini.

## About the Project

TicketPilot is an AI-powered order support agent that answers customer questions about their orders.

Instead of guessing order information, Gemini identifies when it needs external data and requests a Python function to retrieve the actual order details.

The Python function checks a hardcoded order database and sends the result back to Gemini. Gemini then generates a natural-language response for the user.

## Project Objective

The objective is to understand and implement function calling (tool calling) in a Large Language Model application.

## How Does Tool Calling Work?

Tool calling allows an LLM to request an external function when it needs information or functionality that is not directly available to it.

In TicketPilot:

1. The user asks about an order.
2. Gemini analyzes the question.
3. Gemini selects the `lookup_order_status()` function.
4. Gemini sends the required order ID as an argument.
5. Python executes the function.
6. Python retrieves the order details from the sample database.
7. Python sends the function result back to Gemini.
8. Gemini generates the final natural-language response.

## Project Workflow

User Question → Gemini → Tool Selection → Python Function Execution → Tool Response → Gemini Final Answer

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK (`google-genai`)
- Python-dotenv
- VS Code

## Project Structure

```text
TicketPilot/
│
├── main.py
├── README.md
├── .gitignore
├── .env
└── venv/
```

Note: `.env` and `venv/` are excluded from GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/TicketPilot-Tool-Calling-Agent.git
cd TicketPilot-Tool-Calling-Agent
```

### 2. Create a virtual environment

```bash
py -m venv venv
```

### 3. Activate the virtual environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
py -m pip install google-genai python-dotenv
```

### 5. Configure your Gemini API key

Create a `.env` file in the project folder.

Add:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Never upload your actual API key to GitHub.

### 6. Run the application

```bash
py main.py
```

## Sample Orders

| Order ID | Customer | Status |
|---|---|---|
| A123 | Rahul | Shipped |
| A124 | Priya | Processing |
| A125 | Arjun | Delivered |
| A126 | Sneha | Out for delivery |
| A127 | Kiran | Cancelled |

These are fictional sample records created for demonstration purposes.

## Example Interaction

**User:**

What's the status of order A123?

**Gemini tool call:**

```python
lookup_order_status(order_id="A123")
```

**Python function response:**

```python
{
    "customer": "Rahul",
    "status": "Shipped",
    "delivery": "December 16, 2026"
}
```

**Gemini final answer:**

Order A123 (for Rahul) has been shipped and is scheduled to be delivered on December 16, 2026.

## Unknown Order Handling

If the user asks about an order ID that does not exist, the Python function returns:

```python
{"error": "Order not found"}
```

Gemini informs the user that the order could not be found instead of inventing order details.

## Key Learning Outcomes

- Understanding LLM function calling.
- Creating tool schemas using the Google Gen AI SDK.
- Connecting Python functions to Gemini.
- Extracting function names and arguments from model responses.
- Executing tools manually.
- Sending function responses back to an LLM.
- Generating final AI responses using external data.

## Future Improvements

- Connect a real order database.
- Add a customer support interface.
- Integrate multiple support tools.
- Add order cancellation and refund enquiry workflows.
- Build a web-based chatbot interface.

## Internship Assignment

**Program:** SkillMe AI Engineer Internship  
**Week:** 1  
**Assignment:** Your First Tool-Calling LLM Call  
**Project:** TicketPilot – Order Support Agent

Built as a hands-on learning project to understand tool calling in LLM applications.