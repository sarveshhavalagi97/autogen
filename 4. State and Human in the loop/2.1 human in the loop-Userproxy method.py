'''
https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/human-in-the-loop.html
Check the diagram in the link above for UserProxy method.

When we run this code, the assistant will write a 4 line poem about India and will wait for the human 
to provide feedback, and the assistant will keep making changes to the poem as per the human's feedback 
until the human types "APPROVE" to terminate the conversation. The 'input' function in user_agent is 
used to simulate the human's input in this case.
'''

import asyncio
from codecs import StreamReader
from autogen_agentchat.agents import AssistantAgent, UserProxyAgent

from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.ui import Console
import os

model_client = OpenAIChatCompletionClient(
    model="gemini-1.5-flash-8b", # gemini model
    api_key="AIzaSyBLt5iW6Wqfqm4lYlXWZ4RIVlmVB0LKbEE", # gemini api key
)


assistant = AssistantAgent(
    name='Assistant',
    description='you are a great assistant',
    model_client=model_client,
    system_message='You are a really helpful assistant who help on the task given.'
)


user_agent = UserProxyAgent(
    name="UserProxy",
    description='A proxy agent that represent a user',
    input_func=input
)


termination_condition = TextMentionTermination('APPROVE')

team = RoundRobinGroupChat(
    participants=[assistant,user_agent],
    termination_condition=termination_condition
)

stream = team.run_stream(task='Write a nice 4 line poem about India')

async def main():
    await Console(stream)


if(__name__=="__main__"):
    asyncio.run(main())