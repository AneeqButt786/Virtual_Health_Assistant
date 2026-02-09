# Virtual Health Assistant

## Overview

Clinical Decision Support and Virtual Health Coach. Suggests diagnostics and drug alternatives based on clinical inputs, provides nutrition and wellness guidance, with real-time streaming and web search for evidence-based info.

## Features

- Suggest diagnostics based on symptoms
- Suggest drug alternatives
- Wellness advice (weight loss, stress relief, heart health, etc.)
- WebSearchTool for up-to-date evidence
- Streaming responses

## Tech Stack

- Python 3.12+, OpenAI Agents SDK, Chainlit, WebSearchTool, python-dotenv

## Setup

1. cd Virtual_Health_Assistant

2. pip install -r requirements.txt
3. Copy .env.example to .env and set OPENAI_API_KEY

## Run Commands

chainlit run app.py

## Example Use Cases

1. "I have fever and headache - what diagnostics might be recommended?"
2. "What are alternatives to ibuprofen?"
3. "Give me wellness advice for stress relief"
