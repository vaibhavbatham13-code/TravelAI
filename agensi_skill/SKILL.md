
---
name: travelai
description: AI-powered multi-agent travel planning skill that generates personalized itineraries based on destination, duration, budget, travel style, and interests.
---

# TravelAI — Multi-Agent Travel Planner

## Purpose

TravelAI helps users create personalized travel plans using a multi-agent AI system.

## Capabilities

- Recommend travel destinations and attractions.
- Retrieve weather information.
- Generate day-wise travel itineraries.
- Calculate and organize travel budgets.
- Review the generated travel plan.

## Required User Inputs

Collect the following information:

1. Destination
2. Number of days
3. Total budget
4. Travel style
5. Interests

## Execution Instructions

Use the TravelAI backend API to generate travel plans.

Send the user's inputs to the backend through the POST `/plan` endpoint.

Do not invent API results. Present the returned travel plan clearly.

If the backend is unavailable or returns an error, inform the user.

## Output

Present the generated travel plan in a readable structure:

- Destination
- Weather information
- Recommended attractions
- Day-wise itinerary
- Budget summary
- Review and recommendations
