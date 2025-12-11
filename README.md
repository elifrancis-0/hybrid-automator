# Smart Email Drafter 📧

**Smart Email Drafter** is a "Hybrid Automation" microservice designed to simulate enterprise workflow automation. It ingests raw webhook data (JSON), executes business logic to calculate custom quotes, and uses **Groq's Qwen 2.5** model to generate polite, context-aware email responses.

### Key Features
* **JSON Payload Ingestion:** Simulates webhook triggers from tools like Make.com or Zapier.
* **Dynamic Text Parsing:** Robustly extracts quantitative data from unstructured natural language inputs.
* **Business Logic Layer:** auto-calculates pricing estimates based on extracted variables.
* **AI Generation:** Produces human-quality email drafts saved as Markdown.

**Tech Stack:** Python 3, Groq SDK, JSON.