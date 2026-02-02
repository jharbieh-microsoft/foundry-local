# This example demonstrates how to use Foundry Local with the OpenAI Python SDK for tool calling

# Import necessary modules
from openai import OpenAI
import json

from foundry_local import FoundryLocalManager


class ToolCall:

    @staticmethod
    def run():
        # Using Phi-4-mini which has better tool calling support
        # Per Microsoft docs, Phi-4-mini is recommended for function calling
        model_id = "Phi-4-mini-instruct-generic-cpu:5"

        # Create a FoundryLocalManager instance. This will start the Foundry 
        # Local service if it is not already running and load the specified model.
        manager = FoundryLocalManager(model_id)

        client = OpenAI(
            base_url=manager.endpoint,
            api_key=manager.api_key  # API key is not required for local usage
        )

        tools = [
            {
                "type": "function",
                "function": {
                    "name": "get_current_weather",
                    "description": "Get the current weather in a given location",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "city": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco"
                            }
                        },
                        "required": ["city"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "get_typical_weather",
                    "description": "Get the typical weather for a specified city and date / time.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "city": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco"
                            },
                            "datetime": {
                                "type": "string",
                                "description": "The date and time for which to get the typical weather in a format that can be parsed by datetime"
                            }
                        },
                        "required": ["city", "datetime"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "get_date_time",
                    "description": "Get the current date and time in a timezone.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "timeZone": {
                                "type": "string",
                                "description": "The timezone string (e.g., 'America/New_York', 'Europe/London')"
                            }
                        },
                        "required": ["timeZone"]
                    }
                }
            }
        ]

        # Create a running input list we will add to over time
        input_list = [
            {"role": "system", "content": "You are a helpful assistant with some tools. When you are mapping cities to timezones, ensure the timezone string is standard."},
            {"role": "user", "content": "What is the time and weather in Minneapolis, MN?"},
        ]

        # Prompt the model with tools defined
        response = client.chat.completions.create(
            model=manager.get_model_info(model_id).id,
            messages=input_list,
            tools=tools,
            stream=False
        )

        # Add response to input list
        print(response.model_dump_json(indent=2))
        
        # For non-streaming responses, use .message instead of .delta
        message = response.choices[0].message
        
        # Check if tool calls exist
        if not message.tool_calls:
            print("\nNo tool calls found in response. Content:")
            print(message.content)
            return
        
        input_list.append(message)

        # Save tool call outputs for subsequent requests
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        tool_call_arguments = json.loads(tool_call.function.arguments)

        def get_current_weather(city):
            return f"The weather in {city} is sunny with a high of 75°F."

        def get_typical_weather(city, datetime):
            from datetime import datetime as dt
            parsed_datetime = dt.fromisoformat(datetime.replace('Z', '+00:00')) if 'Z' in datetime or '+' in datetime or '-' in datetime else dt.strptime(datetime, '%Y-%m-%d %H:%M:%S')
            return f"The typical weather at {datetime} in {city} is mild with occasional rain."

        def get_date_time(timeZone):
            from datetime import datetime
            import zoneinfo
            if not timeZone or timeZone == "":
                return datetime.now().strftime('%A, %B %d, %Y %I:%M:%S %p')
            else:
                try:
                    tz = zoneinfo.ZoneInfo(timeZone)
                    local_time = datetime.now(tz)
                    return local_time.strftime('%A, %B %d, %Y %I:%M:%S %p')
                except Exception:
                    return f"Invalid timezone: {timeZone}"

        get_tool = {
            'get_current_weather': get_current_weather,
            'get_typical_weather': get_typical_weather,
            'get_date_time': get_date_time,
       }

        # Execute the tool logic
        if tool_name == "get_current_weather":
            result = {f"{tool_name}": get_tool[tool_name](tool_call_arguments["city"])}
        elif tool_name == "get_typical_weather":
            result = {f"{tool_name}": get_tool[tool_name](tool_call_arguments["city"], tool_call_arguments["datetime"])}
        elif tool_name == "get_date_time":
            result = {f"{tool_name}": get_tool[tool_name](tool_call_arguments["timeZone"])}
        else:
            result = {f"{tool_name}": f"Unknown tool: {tool_name}"}

        # Provide tool call results to the model
        input_list.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result),
        })

        print("Final input:")
        for row in input_list:
            print(json.dumps(row, indent=2))

        response = client.chat.completions.create(
            model=manager.get_model_info(model_id).id,
            messages=input_list,
            tools=tools,
            stream=False,
        )

        # The model's response
        print("Final output:")
        print(response.model_dump_json(indent=2))
        print("\n" + response.choices[0].message.content)



if __name__ == "__main__":
    ToolCall.run()