import asyncio
from dolphin_mcp import run_interaction

async def query_model(model_name, prompt):
    result = await run_interaction(
        user_query=prompt,
        model_name=model_name,
        config_path="mcp_config.json"
    )
    return result

async def main():
    model_name = "laravel-mcp-test"
    print("Type your prompt (or 'exit' to quit):")
    while True:
        prompt = input("> ")
        if prompt.strip().lower() in {"exit", "quit"}:
            break
        response = await query_model(model_name, prompt)
        print("Laravel MCP says:", response)

asyncio.run(main())