import asyncio, os 
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters
from groq import Groq
from dotenv import load_dotenv
from utils import get_response_from_llm

load_dotenv() 

server_params = StdioServerParameters(
    command="uv",
    args=["run" , "mcp_server.py"],
    env=None 
)

async def main():
    async with stdio_client(server_params) as (read_stream,write_stream):
        async with ClientSession(read_stream=read_stream , write_stream=write_stream) as session:
            await session.initialize()
            tool_response = await session.list_tools()
            print("Available Tools :- " , [t.name for t in tool_response.tools])

            query = "How to publish a package using uv on gitlab?"
            library = "uv"
            res = await session.call_tool(
                "get_docs",
                arguments={'query' : query , 'library' : library}
            )

            context = res.content
            user_prompt_with_context = f"Query : {query} , Context : {context}"

            # LLM function to create human readable format
            system_prompt = """ 
            Answer only using the provided context. If info is missing say i dont know.
            Keep every 'SOURCE:' line exactly: list sources at the end.
            
            """ 
            answer = get_response_from_llm(user_prompt=user_prompt_with_context , system_prompt=system_prompt) 
            print('Answer :- ' , answer)

if __name__ == "__main__":
    asyncio.run(main())