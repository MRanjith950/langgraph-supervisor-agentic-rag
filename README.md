
# Supervisor-Based Agentic RAG using LangGraph

## Project Overview

An end-to-end Agentic Retrieval-Augmented Generation (RAG) application built using LangGraph that intelligently routes user queries to different knowledge sources based on the nature of the question.

The application uses a supervisor agent to decide whether to retrieve information from a PDF knowledge base, perform a web search, or generate a response directly using a Large Language Model (LLM).

Before returning the response to the user, a validator node evaluates the generated answer and determines whether it should be accepted or rejected.

## Problem Statement

Traditional RAG systems generally follow a fixed retrieval pipeline, where every user query is sent to a knowledge base regardless of the type of question.

However, not every question requires document retrieval. Some questions require real-time information from the internet, while others can be answered directly by an LLM.

This project addresses this limitation by introducing a supervisor-based agentic workflow that dynamically selects the appropriate information source and validates the generated response before returning it to the user.

## Project Objectives

- Build a supervisor-based agentic workflow using LangGraph.
- Implement intelligent query routing.
- Retrieve relevant information from a PDF knowledge base.
- Integrate web search for external information.
- Generate direct responses using an LLM.
- Validate generated responses.
- Handle failed or invalid responses using conditional routing.

## System Architecture

![Agentic RAG Architecture](architecture/architecture.png)


## Knowledge Base

This project uses the Consumer Credit Card Market Report 2025, published by the Consumer Financial Protection Bureau (CFPB), as its primary knowledge source.

The report was published on December 30, 2025, and provides a comprehensive analysis of the United States consumer credit card market through the end of 2024.

## How It Works

### Step 1: User Query

The user submits a question to the application. The question is stored in the LangGraph state and passed to the supervisor node.

### Step 2: Supervisor Node

The supervisor analyzes the user query and determines the appropriate execution path.

It selects one of the following:

- RAG Node — for questions related to the PDF knowledge base.
- Web Search — for questions requiring external or current information.
- LLM Node — for general questions that do not require external retrieval.

### Step 3: Knowledge Retrieval and Response Generation

**RAG Node**

The PDF document is loaded, parsed, divided into smaller chunks, converted into embeddings, and stored in a vector database during knowledge base preparation.

When the RAG node is selected, relevant document chunks are retrieved and provided to the LLM to generate a context-based response.

**Web Search Tool**

The web search tool retrieves relevant information from the internet to support questions requiring external knowledge.

**LLM Node**

The LLM generates a direct response for general questions without accessing the PDF knowledge base or web search.

### Step 4: Validator Node

The validator evaluates the generated response based on its relevance, completeness, and available supporting information.

Based on the validation result, the workflow routes the response to either the final node or the failed node.

### Step 5: Final Node

If the response passes validation, the application returns the generated answer to the user.

### Step 6: Failed Node

If the response fails validation, the application handles the failure instead of returning an unverified answer.

## Agentic AI Concepts Implemented

| Concept | Implementation |
|---|---|
| Decision-making | Supervisor node |
| Agent orchestration | LangGraph StateGraph |
| Dynamic routing | Conditional edges |
| Tool calling | Web search integration |
| Knowledge retrieval | PDF-based RAG |
| State management | Shared LangGraph state |
| Response generation | Large Language Model |
| Response evaluation | Validator node |
| Failure handling | Failed node |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangGraph | Agent workflow and orchestration |
| LangChain | LLM and retrieval integration |
| Large Language Model | Query routing and response generation |
| Embedding Model | Document vector representation |
| Vector Database | Semantic search and retrieval |
| PDF Document Loader | Document loading and parsing |
| Web Search Tool | External information retrieval |

## Key Features

- Supervisor-based agentic architecture
- Dynamic query routing
- PDF-based knowledge retrieval
- Web search integration
- Direct LLM response generation
- Conditional workflow execution
- Response validation
- Failure handling


## Conclusion

This project demonstrates how traditional RAG can be extended with agentic capabilities using LangGraph. By combining intelligent query routing, multiple knowledge sources, and response validation, the application provides a more flexible and controlled approach to answering user queries.