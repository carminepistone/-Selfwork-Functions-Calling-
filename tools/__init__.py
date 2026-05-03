import os
import json
from datetime import datetime
from openai import OpenAI
import chainlit as cl
from dotenv import load_dotenv
from tools import ServiceInfoTool, ScheduleTool, BookingTool


load_dotenv()

OPENAI_KEY = os.getenv('OPENAI_KEY')

client = OpenAI(api_key=OPENAI_KEY)

service_tool = ServiceInfoTool()
schedule_tool = ScheduleTool()
booking_tool = BookingTool()

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_service_info",
            "description": "Ottiene informazioni su una prestazione medica specifica",
            "parameters": {
                "type": "object",
                "properties": {
                    "service_name": {
                        "type": "string",
                        "description": "Nome della prestazione medica"
                    }
                },
                "required": ["service_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_available_slots",
            "description": "Ottiene gli slot disponibili per una prestazione medica",
            "parameters": {
                "type": "object",
                "properties": {
                    "service_name": {
                        "type": "string",
                        "description": "Nome della prestazione medica (opzionale)"
                    },
                    "start_date": {
                        "type": "string",
                        "description": "Data di inizio ricerca (formato YYYY-MM-DD)"
                    }
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "book_appointment",
            "description": "Prenota un appuntamento con un medico",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {
                        "type": "string",
                        "description": "Data desiderata (formato YYYY-MM-DD)"
                    },
                    "time": {
                        "type": "string",
                        "description": "Orario desiderato (formato HH:MM)"
                    },
                    "doctor_id": {
                        "type": "string",
                        "description": "ID del medico (opzionale)"
                    }
                },
                "required": ["date", "time"]
            }
        }
    }
]


def handle_tool_call(tool_call) -> str:
    result = None

    function_args = json.loads(tool_call.function.arguments)

    print("*" * 80)
    print("function name: ", tool_call.function.name)
    print("function args: ", function_args)
    print("*" * 80)

    if tool_call.function.name == "get_service_info":
        result = service_tool.get_info(**function_args)
    elif tool_call.function.name == "get_available_slots":
        result = schedule_tool.get_slots(**function_args)
    elif tool_call.function.name == "book_appointment":
        result = booking_tool.book_appointment(**function_args)

    print("result: ", result)
    print("*" * 80)

    return result


def llm(messages):
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
    )
    return completion


@cl.on_chat_start
def on_chat_start():
    today = datetime.today().strftime("%Y-%m-%d")
    cl.user_session.set("messages", [
        {
            "role": "developer",
            "content": (
                f"Sei un assistente specializzato in uno studio medico. "
                f"Puoi fornire informazioni sulle prestazioni disponibili, "
                f"mostrare gli slot liberi e aiutare a prenotare appuntamenti con i medici. "
                f"Rispondi sempre in modo chiaro, professionale ed empatico. "
                f"Ricordati che siamo nel 2026, oggi è il {today}."
            )
        }
    ])


@cl.on_message
async def main(message: cl.Message):

    user_message = message.content
    messages = cl.user_session.get("messages")
    messages.append({"role": "user", "content": user_message})

    while True:
        # invio conversazione
        completion = llm(messages)

        #  legge risposta
        response_message = completion.choices[0].message
        tool_calls = response_message.tool_calls

        if response_message.refusal:
            break

        if response_message.content:
            messages.append(response_message)
            break

        # chiamate strumenti
        if tool_calls:
            messages.append(response_message)

            for tool_call in tool_calls:
                function_response = handle_tool_call(tool_call)

                messages.append(
                    {
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": tool_call.function.name,
                        "content": function_response,
                    }
                )

    # Salva i messaggi
    cl.user_session.set("messages", messages)

    # risposta finale
    await cl.Message(
        author="assistant",
        content=messages[-1].content
    ).send()