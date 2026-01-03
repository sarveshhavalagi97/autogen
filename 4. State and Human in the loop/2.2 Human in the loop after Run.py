'''
https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/human-in-the-loop.html
Check the diagram in the link above for UserProxy method.

Unlike the previous method in 2.1 where it asked for human feedback only while executing UserProxy agent, 
this method asks for human feedback after executing every agent and modifies the o/p of respective agent 
accordingly.
'''

import asyncio
from codecs import StreamReader
from autogen_agentchat.agents import AssistantAgent

from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from dotenv import load_dotenv
from autogen_agentchat.ui import Console
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
model_client = OpenAIChatCompletionClient(model='gpt-4o')


assistant = AssistantAgent(
    name='Writer',
    description='you are a great writer',
    model_client=model_client,
    system_message='You are a really helpful writer who writes in less then 30 words.'
)

assistant2 = AssistantAgent(
    name='Reviewer',
    description='you are a great reviewer',
    model_client=model_client,
    system_message='You are a really helpful reviewer who writes in less then 30 words..'
)

assistant3 = AssistantAgent(
    name='Editor',
    description='you are a great editor',
    model_client=model_client,
    system_message='You are a really helpful editor who writes in less then 30 words..'
)


team = RoundRobinGroupChat(
    participants=[assistant,assistant2,assistant3],
    max_turns = 3
)


async def main():
    task = ' Write a 3 line poem about sky'

    while True:
        stream = team.run_stream(task=task)
        await Console(stream)

        feedback = input('Please Provide your feedback (type "exit" to stop)')
        if(feedback.lower().strip()=='exit'):
            break

        task = feedback

if (__name__=="__main__"):
    asyncio.run(main())
