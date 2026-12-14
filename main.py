
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# --------------------------------
# STEP 1: Sample Order Database
# --------------------------------

orders = {
    "A123": {
        "customer": "Rahul",
        "status": "Shipped",
        "delivery": "December 16, 2026"
    },
    "A124": {
        "customer": "Priya",
        "status": "Processing",
        "delivery": "December 18, 2026"
    },
    "A125": {
        "customer": "Arjun",
        "status": "Delivered",
        "delivery": "December 12, 2026"
    },
    "A126": {
        "customer": "Sneha",
        "status": "Out for delivery",
        "delivery": "December 14, 2026"
    },
    "A127": {
        "customer": "Kiran",
        "status": "Cancelled",
        "delivery": "Not applicable"
    }
}

# --------------------------------
# STEP 2: Python Tool Function
# --------------------------------

def lookup_order_status(order_id: str) -> dict:
    """Look up the current shipping status of an order by its ID."""

    if order_id in orders:
        return orders[order_id]

    return {"error": "Order not found"}


# Test Python function

print("Testing known order:")
print(lookup_order_status("A123"))

print("\nTesting unknown order:")
print(lookup_order_status("A999"))


# --------------------------------
# STEP 3: Define Gemini Tool Schema
# --------------------------------

lookup_order_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Look up the current shipping status of an order by its ID.",
    parameters_json_schema={
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The unique ID of the customer's order."
            }
        },
        "required": ["order_id"]
    }
)

tool = types.Tool(
    function_declarations=[lookup_order_tool]
)

print("\nTool schema created successfully!")
print(lookup_order_tool)


# --------------------------------
# STEP 4: Connect to Gemini
# --------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


# --------------------------------
# STEP 5: Send User Question
# --------------------------------

user_question = "What's the status of order A999?"

response = client.models.generate_content(
    model=MODEL,
    contents=user_question,
    config=types.GenerateContentConfig(
        tools=[tool]
    )
)

print("\n--- RAW GEMINI RESPONSE ---")
print(response)


# --------------------------------
# STEP 6: Extract Function Call
# --------------------------------

print("\n--- FUNCTION CALLS ---")
print(response.function_calls)

if not response.function_calls:
    print("Gemini did not request a function.")
    print("Gemini response:", response.text)

else:

    function_call = response.function_calls[0]

    if function_call.name == "lookup_order_status":

        order_id = function_call.args["order_id"]

        print("\n--- EXECUTING PYTHON FUNCTION ---")
        print("Function name:", function_call.name)
        print("Order ID:", order_id)

        result = lookup_order_status(order_id)

        print("\n--- PYTHON FUNCTION RESULT ---")
        print(result)


        # --------------------------------
        # STEP 7: Send Tool Response to Gemini
        # --------------------------------

        tool_response = types.Part.from_function_response(
            name=function_call.name,
            response=result,
        )

        print("\n--- SENDING TOOL RESPONSE TO GEMINI ---")
        print(tool_response)


        # --------------------------------
        # STEP 8: Generate Final Gemini Answer
        # --------------------------------

        final_response = client.models.generate_content(
            model=MODEL,
            contents=[
                user_question,
                response.candidates[0].content,
                types.Content(
                    role="user",
                    parts=[tool_response],
                ),
            ],
            config=types.GenerateContentConfig(
                tools=[tool]
            ),
        )

        print("\n--- FINAL GEMINI ANSWER ---")
        print(final_response.text)

    else:
        print("Unknown function requested:", function_call.name)
