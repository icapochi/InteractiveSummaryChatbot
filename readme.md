# v1: LLM-Database Integration Test

**Research Focus**  
Testing RAG-based personalization - can I inject database context into prompts to get tailored outputs? Wanted to understand how data flows between components and how multiple agents could work in the same environment.

**What I Tested**  
LM Studio for local model experimentation and Groq's API to get a feel for what production-viable speeds should look like. End system will run locally once I have the resources.

Working with MongoDB gave me practical experience with NoSQL indexing and retrieval patterns. Understanding how to structure and query data matters when you're feeding context to models.

**Next**  
Build the full pipeline: web interface → LLM → voice model → audio playback. Need to measure end-to-end latency and see where the bottlenecks are. Gotta use more commits to track my tests too