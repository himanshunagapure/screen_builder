# AI Screen Builder - Technical Documentation

## Table of Contents
1. [Overview](#overview)
2. [Architecture](#architecture)
   - [Frontend](#frontend)
   - [Backend](#backend)
   - [AI Integration](#ai-integration)
3. [Data Flow](#data-flow)
4. [Component Generation](#component-generation)
5. [Theme System](#theme-system)
6. [Error Handling](#error-handling)
7. [API Endpoints](#api-endpoints)
8. [Development Setup](#development-setup)
9. [Deployment](#deployment)

## Overview

The AI Screen Builder is a sophisticated web application that transforms natural language descriptions into functional UI components. It leverages AI to interpret user intents and generates responsive, themeable React components that can be previewed and customized in real-time.

## Architecture

### Frontend

The frontend is built with **Angular** (v16+) and follows a component-based architecture:

- **App Component**: Root component that orchestrates the main layout
- **Left Panel**: Handles user input, theme settings, and component library
- **Center Preview**: Renders the generated UI components in real-time
- **Right Inspector**: Provides detailed inspection and editing of selected components
- **Bottom Panel**: Displays logs and debugging information
- **Top Navigation**: Contains app-wide actions and navigation

**Key Technologies**:
- Angular 16+
- Tailwind CSS for styling
- RxJS for state management
- Angular's HttpClient for API communication

### Backend

The backend is a **FastAPI** (Python) service that processes user requests and generates UI specifications:

- **Main Application** (`main.py`): Sets up the FastAPI app and routes
- **AI Processor** (`ai_processor.py`): Handles natural language processing using Google's Gemini AI
- **Component Generator** (`component_generator.py`): Converts screen specifications into React components
- **Models** (`models/screen_spec.py`): Defines the data structures for screen specifications

**Key Technologies**:
- FastAPI
- Google's Generative AI (Gemini)
- Pydantic for data validation
- Uvicorn ASGI server

### AI Integration

The system uses **Google's Gemini** AI to process natural language prompts and generate structured UI specifications. The AI is responsible for:

1. Understanding the user's intent from the natural language prompt
2. Determining the appropriate screen type (dashboard, form, etc.)
3. Extracting theme preferences from the prompt
4. Generating a structured specification of UI components

## Data Flow

1. **User Input**
   - User enters a natural language description in the left panel
   - Optionally customizes theme colors and screen type
   - Clicks "Generate Screen"

2. **Frontend Processing**
   - Left panel component captures the input and theme preferences
   - Packages the data into a request payload
   - Sends a POST request to `/generate-screen`

3. **Backend Processing**
   - FastAPI receives the request and validates the input
   - `AIProcessor` processes the prompt using Gemini AI
   - AI generates a structured `ScreenSpecification`
   - `ComponentGenerator` converts the specification into React components
   - Backend returns the generated components and specification

4. **Rendering**
   - Frontend receives the response
   - Center Preview component renders the generated components
   - Right Inspector updates with component properties
   - Bottom Panel logs the API interaction

## Component Generation

The component generation process follows these steps:

1. **Prompt Analysis**
   - Extract key UI elements and their relationships
   - Identify component types (forms, tables, buttons, etc.)
   - Determine layout requirements

2. **Screen Specification**
   - Create a `ScreenSpecification` object containing:
     - Screen type (dashboard, form, etc.)
     - List of UI components
     - Layout information
     - Theme settings
     - Component properties and actions

3. **Component Generation**
   - For each component in the specification:
     - Select the appropriate template
     - Apply theme and styling
     - Set up event handlers and data bindings
     - Generate React component code

4. **Response Assembly**
   - Package generated components
   - Include metadata and layout information
   - Return the complete specification

## Theme System

The theme system allows for dynamic styling of generated components:

- **Theme Properties**:
  - Primary color
  - Secondary color
  - Accent color
  - Background color
  - Text color
  - Font family

- **Implementation**:
  - Theme preferences are captured in the frontend
  - Sent to the backend with the generation request
  - Applied consistently across all generated components
  - Can be edited in real-time through the UI

## Error Handling

The system implements comprehensive error handling:

1. **Frontend**
   - Form validation
   - Network error handling
   - Loading states
   - User-friendly error messages

2. **Backend**
   - Input validation with Pydantic
   - AI processing error handling
   - Fallback mechanisms for AI failures
   - Detailed error responses

3. **Logging**
   - API request/response logging
   - Error tracking
   - Performance metrics

## API Endpoints

### `POST /generate-screen`

**Request Body**:
```typescript
{
  prompt: string;           // Natural language description
  theme_preferences?: {     // Optional theme overrides
    primary_color?: string;
    secondary_color?: string;
    accent_color?: string;
    background_color?: string;
    text_color?: string;
    font_family?: string;
  };
  screen_type?: string;     // Optional screen type hint
}
```

**Response**:
```typescript
{
  success: boolean;
  screen_spec?: ScreenSpecification;  // Full screen specification
  components?: Component[];           // Generated React components
  error?: string;                     // Error message if failed
}
```

### `GET /health`

**Response**:
```json
{
  "status": "healthy",
  "service": "ai-screen-builder"
}
```

## Development Setup

### Prerequisites

- Node.js 18+
- Python 3.10+
- Google API Key for Gemini AI

### Frontend Setup

```bash
cd frontend-ng
npm install
npm start
```

### Backend Setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your Google API key
   ```

4. Start the backend server:
   ```bash
   uvicorn main:app --reload
   ```

## Deployment

### Frontend

Build for production:
```bash
cd frontend-ng
npm run build
```

### Backend

For production deployment, consider using:
- Gunicorn with Uvicorn workers
- Nginx as a reverse proxy
- Environment-based configuration
- Process manager (PM2, systemd)

Example Gunicorn command:
```bash
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

## License

[Specify your license here]

## Contributing

[Your contribution guidelines here]
