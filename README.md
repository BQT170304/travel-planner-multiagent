# Travel Planner Multi-Agent System

A distributed travel planning system built using Agent-to-Agent (A2A) communication with JSON-RPC 2.0 protocol. This system leverages multiple specialized agents to provide comprehensive travel planning services.

## 🏗️ Architecture

The system follows a microservices architecture where each agent operates as an independent service, communicating through lightweight JSON-RPC 2.0 protocol.

### Agent Overview

- **Planner Agent (PA)**: Central orchestrator that coordinates travel planning requests
- **Flight Agent (FA)**: Specialized in flight search and booking operations
- **Hotel Agent (HA)**: Handles accommodation search and reservations
- **Activity Agent (AA)**: Discovers and manages local activities and attractions
- **User Interface Agent (UIA)**: Manages user interactions and presentation

## 🛠️ Technology Stack

- **Communication Protocol**: JSON-RPC 2.0
- **Architecture Pattern**: Agent-to-Agent (A2A)
- **Data Format**: JSON
- **Deployment**: Monorepo

## 🏃‍♂️ Getting Started

### Prerequisites
- Python 3.11+
- Docker (recommended)
- LLM key
