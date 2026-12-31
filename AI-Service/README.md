# CodePerf AI Service — Deep 56-Day Roadmap

> **Goal:** Build a production-oriented AI code-review/RAG system inside CodePerf, while learning Python, FastAPI, embeddings, pgvector, LLMs, RAG, async jobs, evaluation, security, and frontend integration.
>
> **Study model:** Office = theory/reading only. Home = implementation.  
> **Week 1:** Python only; no CodePerf implementation.  
> **Week 2 onward:** every practical task goes into CodePerf's `ai-service`; avoid throwaway projects.  
> **Migration:** MySQL → PostgreSQL is intentionally excluded and remains a separate block after this roadmap.

---

## 0. Final Outcome

By Day 56, the target architecture is:

```text
React
  ↓
Node / Express
  ↓
Create AI Review Job
  ↓
BullMQ / Worker
  ↓
Python FastAPI AI Service
  ├── Submission / code preprocessing
  ├── Chunking
  ├── Embedding
  ├── pgvector retrieval
  ├── Prompt construction
  ├── LLM provider
  └── Structured validation
  ↓
Review persistence
  ↓
Node API
  ↓
React Submission Result Page
```

The system should support:

- asynchronous AI review jobs
- structured review output
- embedding generation
- pgvector retrieval
- code-aware context
- RAG
- retries/timeouts
- rate limiting/backoff
- logging
- idempotency
- evaluation dataset
- basic AI security controls
- frontend loading/error/result states

---

# WEEK 1 — Python Foundations

**Rule:** No CodePerf code this week.

## Day 1 — Python Basics

### Office — Study

Learn:

- Python syntax and indentation
- variables
- dynamic typing
- `int`, `float`, `str`, `bool`, `None`
- arithmetic/comparison/logical operators
- assignment operators
- `input()`
- `print()`
- type conversion
- comments
- Python naming conventions

Map concepts to JavaScript/C++:

| Concept | Python |
|---|---|
| variable | `x = 10` |
| boolean | `True / False` |
| null | `None` |
| string | `str` |
| integer | `int` |
| type conversion | `int("10")` |

### Home — Practice

Build:

1. calculator
2. Celsius/Fahrenheit converter
3. variable swap
4. simple bill calculator
5. input → conversion → output exercises

### Done when

You can write a 30–50 line Python script without constantly checking syntax.

---

## Day 2 — Control Flow

### Office — Study

Learn:

- `if / elif / else`
- nested conditions
- `for`
- `while`
- `range`
- `break`
- `continue`
- `pass`
- truthiness

Understand:

```python
for item in items:
    ...
```

and how it differs from JS/C++ loops.

### Home — Practice

Build:

- FizzBuzz
- prime checker
- palindrome number
- factorial
- multiplication table
- pattern printing
- number guessing game

### Done when

You can solve basic loop problems without translating JS syntax mentally.

---

## Day 3 — Functions

### Office — Study

Learn:

- function definition
- parameters
- positional arguments
- keyword arguments
- default arguments
- return
- `*args`
- `**kwargs`
- local/global scope
- mutable vs immutable arguments
- first-class functions

### Home — Practice

Refactor Day 1–2 scripts into reusable functions.

Create functions such as:

```text
calculate()
is_prime()
factorial()
convert_temperature()
```

Also practice functions accepting `*args` and `**kwargs`.

### Done when

You understand what a Python function receives, returns, and closes over.

---

## Day 4 — Data Structures

### Office — Study

Learn deeply:

- list
- tuple
- dictionary
- set
- indexing
- slicing
- `append`
- `extend`
- `insert`
- `pop`
- `remove`
- `get`
- `items`
- `keys`
- `values`
- membership
- nested structures

Understand why dictionaries will be especially important for JSON/API work.

### Home — Practice

Create nested JSON-like data:

```text
users
  └── submissions
       ├── language
       ├── code
       └── result
```

Practice:

- filtering
- updating
- adding
- deleting
- searching
- grouping

### Done when

You can comfortably manipulate nested API-style data.

---

## Day 5 — Strings + File I/O

### Office — Study

Learn:

- slicing
- `split`
- `join`
- `strip`
- `replace`
- `find`
- `startswith`
- `endswith`
- f-strings
- multiline strings
- encoding basics
- `open`
- read/write/append
- `with`

### Home — Practice

Build:

**Text Analyzer**

Input:

```text
sample.txt
```

Output:

```text
lines
words
characters
unique words
top repeated words
```

Handle files safely.

---

## Day 6 — OOP

### Office — Study

Learn:

- class
- object
- `__init__`
- instance attributes
- methods
- class attributes
- inheritance
- method overriding
- `super()`
- composition
- basic abstraction

Map it to your C++ knowledge.

### Home — Practice

Build:

```text
Submission
   ↓
CppSubmission
PythonSubmission
JavaSubmission
```

Each subclass should implement language-specific behavior.

### Done when

You can understand an existing Python class without feeling that OOP syntax is unfamiliar.

---

## Day 7 — Exceptions + Environment

### Office — Study

Learn:

- `try`
- `except`
- `else`
- `finally`
- raising exceptions
- custom exceptions
- list/dict/set comprehensions
- `venv`
- `pip`
- `requirements.txt`
- environment variables

### Home — Phase-0 CLI

Finish a small Python CLI:

```text
folder
 ↓
scan source files
 ↓
detect supported extensions
 ↓
count lines
 ↓
count functions approximately
 ↓
print report
```

Wrap file operations in exception handling.

### Week 1 checkpoint

You should be able to:

- read Python
- write Python
- use classes
- manipulate dictionaries/lists
- read files
- handle exceptions
- create a virtual environment
- install packages

---

# WEEK 2 — FastAPI + AI Service Skeleton

## Day 8 — FastAPI Fundamentals

### Office — Study

Learn:

- ASGI
- FastAPI
- Uvicorn
- routing
- request/response lifecycle
- FastAPI vs Express
- dependency concept
- automatic OpenAPI documentation

### Home — CodePerf

Create:

```text
ai-service/
├── app/
│   ├── main.py
│   └── ...
├── requirements.txt
└── .env
```

Implement:

```text
GET /health
```

Return service status.

### Done when

Node can eventually treat the Python service like another internal HTTP service.

---

## Day 9 — Pydantic

### Office — Study

Learn:

- `BaseModel`
- fields
- required/optional fields
- default values
- type validation
- nested models
- response models
- serialization

### Home

Create the first CodePerf AI contract models.

Example conceptual contract:

```text
SubmissionReviewRequest
SubmissionReviewResponse
```

Do not call the LLM yet.

---

## Day 10 — Params + Async

### Office — Study

Learn:

- path parameters
- query parameters
- request body
- `async def`
- `await`
- coroutine
- I/O-bound work
- what async does NOT make faster

### Home

Add a small async endpoint.

Test with Postman/curl.

Document:

```text
request
response
status codes
```

---

## Day 11 — Error Handling

### Office — Study

Learn:

- `HTTPException`
- status codes
- validation errors
- global exception handling
- expected vs unexpected errors

### Home

Add consistent errors to AI service endpoints.

Define an error response format.

Example:

```json
{
  "error": {
    "code": "INVALID_SUBMISSION",
    "message": "..."
  }
}
```

---

## Day 12 — Project Structure

### Office — Study

Learn:

- routers
- services
- schemas
- configuration
- dependency injection
- separation of concerns

### Home

Refactor:

```text
ai-service/
└── app/
    ├── main.py
    ├── routers/
    ├── schemas/
    ├── services/
    ├── config/
    └── utils/
```

Keep business logic out of routes.

---

## Day 13 — Node ↔ Python

### Office — Study

Understand:

```text
Node HTTP client
       ↓
FastAPI
       ↓
Pydantic validation
       ↓
response
```

Study:

- HTTP timeout
- connection failure
- serialization
- service-to-service communication

### Home

From CodePerf Node backend:

```text
Node → GET /health → ai-service
```

Add timeout and proper error handling.

### Done when

The two services communicate reliably.

---

## Day 14 — Buffer / Review

### Home

Finish all Week 2 work.

Checklist:

- [ ] Python environment
- [ ] FastAPI
- [ ] `/health`
- [ ] Pydantic
- [ ] errors
- [ ] routers
- [ ] config
- [ ] Node → Python
- [ ] documentation

Commit only after the skeleton is stable.

---

# WEEK 3 — AI Fundamentals + Contract Design

## Day 15 — AI/ML/LLM Fundamentals

### Office — Study

Understand:

```text
AI
 └── ML
      └── Deep Learning
           └── Transformer models
                └── LLMs
```

Learn:

- training vs inference
- model
- parameters
- weights
- inference
- LLM

### Home

Write a one-page explanation in your own words.

No implementation required.

---

## Day 16 — Tokens + Context

### Office — Study

Learn:

- token
- tokenization
- input tokens
- output tokens
- context window
- token limits
- why code tokenization differs from normal prose
- token cost
- latency relationship

### Home

Use a tokenizer and compare:

- English
- C++
- JavaScript
- long source code

Record token counts.

### Key question

How large a CodePerf submission can your AI pipeline safely send?

---

## Day 17 — Embeddings

### Office — Study

Learn:

```text
text/code
   ↓
embedding model
   ↓
vector
```

Understand:

- semantic representation
- vector dimensions
- similarity
- cosine similarity
- nearest neighbors
- embedding model limitations

### Home

Generate embeddings for:

- similar code
- unrelated code
- similar explanations

Observe similarity.

---

## Day 18 — Model vs API

### Office — Study

Understand:

```text
Your application
      ↓
provider API
      ↓
model
      ↓
inference
      ↓
response
```

Learn:

- API key handling
- model selection
- temperature
- max output
- latency
- cost
- timeout

### Home

Make your first raw LLM API call from Python.

Keep it tiny.

Input:

```text
Review this short C++ function.
```

Print response.

---

## Day 19 — Review Endpoint Contract

### Office — Study

Design the API before implementing it.

Define:

```text
POST /get-submission-review
```

Input should eventually contain only what the AI service actually needs.

Consider:

- submission ID
- source code
- language
- problem statement
- execution result
- time complexity data
- memory data

### Home

Create Pydantic request/response models.

---

## Day 20 — Provider Abstraction

### Office — Study

Understand the existing CodePerf `LLMProvider` pattern.

Learn why provider abstraction matters:

```text
Review Service
      ↓
LLMProvider
   ↙       ↘
Provider A Provider B
```

### Home

Lock the Node ↔ Python contract.

Document:

- request
- response
- errors
- timeouts
- versioning expectations

---

## Day 21 — Buffer / Review

Verify:

- [ ] token understanding
- [ ] context limits
- [ ] embeddings
- [ ] raw LLM call
- [ ] API contract
- [ ] provider abstraction

---

# WEEK 4 — Embeddings + PostgreSQL/pgvector

> PostgreSQL is used here because vector storage is part of the AI architecture. This is **not** the full MySQL → PostgreSQL migration.

## Day 22 — Cosine Similarity

### Office

Understand:

- vector direction
- similarity
- distance
- cosine similarity
- why magnitude matters less for cosine similarity

### Home

Implement cosine similarity manually in Python.

Test:

```text
identical vectors
similar vectors
orthogonal vectors
opposite vectors
```

---

## Day 23 — Embedding Models

### Office

Study:

- embedding model architecture at a high level
- dimensions
- code embeddings vs text embeddings
- local vs hosted embedding models
- `nomic-embed-text`
- model tradeoffs

### Home

Generate embeddings for CodePerf examples.

Compare dimensions and similarity.

---

## Day 24 — pgvector Basics

### Office

Learn:

- PostgreSQL extensions
- `vector` type
- vector dimensions
- similarity search
- distance operators
- storing embeddings

### Home

Create a test vector table.

Concept:

```text
id
content
metadata
embedding
```

Insert sample vectors.

---

## Day 25 — Vector Indexing

### Office

Study:

- exact search
- approximate nearest-neighbor search
- HNSW
- IVFFlat
- recall vs latency
- index tradeoffs

Do not memorize configuration values yet.

### Home

Insert a meaningful sample dataset.

Compare:

```text
without index
with index
```

Understand the query plan conceptually.

---

## Day 26 — CodePerf Embedding Pipeline

### Office

Design:

```text
submission
 ↓
normalize
 ↓
chunk
 ↓
embed
 ↓
store
```

Decide what metadata is required.

Recommended metadata:

```text
submission_id
file_path
language
symbol
start_line
end_line
chunk_type
```

### Home

Implement the pipeline for real CodePerf submission code.

No fake demo dataset.

---

## Day 27 — Background Indexing

### Office

Study:

- BullMQ jobs
- workers
- retries
- job state
- idempotency
- background processing

### Home

Wire:

```text
Submission
 ↓
BullMQ
 ↓
Embedding job
 ↓
AI service
 ↓
pgvector
```

Make the operation idempotent.

---

## Day 28 — Buffer / Review

Verify:

- [ ] embeddings work
- [ ] vector storage works
- [ ] retrieval query works
- [ ] real submission can be embedded
- [ ] background indexing works
- [ ] duplicate jobs don't create duplicate records

---

# WEEK 5 — LLM Calling + Prompt Engineering

## Day 29 — LLM Request Structure

### Office

Study:

- system message
- user message
- context
- temperature
- max output
- model selection
- structured responses
- timeout

### Home

Create the first reusable LLM service function.

---

## Day 30 — Prompt Engineering

### Office

Learn:

- explicit instructions
- role/context
- constraints
- output schema
- avoiding ambiguous instructions
- separating data from instructions

### Home

Create CodePerf review prompt v1.

Test on:

- good code
- poor code
- buggy code
- inefficient code

Keep versions of prompts.

---

## Day 31 — Few-Shot + Structured Output

### Office

Study:

- few-shot examples
- JSON schema
- structured output
- validation
- malformed output
- hallucinated fields

### Home

Make review output structured.

Pipeline:

```text
LLM
 ↓
structured output
 ↓
Pydantic validation
 ↓
business validation
```

Never treat raw model output as trusted application data.

---

## Day 32 — LLMProvider

### Office

Study provider abstraction and dependency boundaries.

### Home

Implement:

```text
LLMProvider
    ↓
Concrete provider
```

Keep API keys and provider-specific code isolated.

---

## Day 33 — Review Service

### Office

Design:

```text
review endpoint
      ↓
review service
      ↓
provider
```

### Home

Connect the LLM provider to:

```text
POST /get-submission-review
```

Return the structured review.

---

## Day 34 — Real Submission Testing

### Office

Study evaluation basics:

- expected output
- regression cases
- deterministic tests
- qualitative review

### Home

Run 2–3 real CodePerf submissions.

Record:

- prompt
- input
- output
- latency
- token usage if available
- failures
- incorrect feedback

---

## Day 35 — Buffer / Review

Stabilize Week 5.

---

# WEEK 6 — Code-Aware RAG

## Day 36 — Chunking

### Office

Study:

- fixed-size chunking
- overlap
- semantic chunking
- function-based chunking
- class-based chunking
- AST-aware chunking
- metadata preservation

For CodePerf, prioritize **code-aware chunks** over blindly splitting every N characters.

### Home

Implement:

```text
source file
 ↓
language detection
 ↓
function/class/module chunks
 ↓
metadata
```

Preserve line numbers.

---

## Day 37 — Retrieval

### Office

Understand:

```text
query
 ↓
query embedding
 ↓
vector search
 ↓
top-k chunks
```

Study:

- top-k
- similarity threshold
- metadata filtering
- relevance

### Home

Implement retrieval from pgvector.

Test queries such as:

```text
"find similar algorithm"
"find function related to memory allocation"
"find similar code pattern"
```

---

## Day 38 — Augmentation

### Office

Learn how retrieved context enters the prompt.

Understand:

```text
instructions
+
submission
+
retrieved context
```

Also learn context budget management.

### Home

Build a prompt template that safely injects retrieved chunks.

Include source metadata so the LLM knows where context came from.

---

## Day 39 — Complete RAG

### Office

Understand the full pipeline:

```text
Retrieve
   ↓
Augment
   ↓
Generate
```

### Home

Wire:

```text
submission
 ↓
query embedding
 ↓
pgvector
 ↓
top-k context
 ↓
prompt
 ↓
LLM
 ↓
structured review
```

This is the first real CodePerf RAG milestone.

---

## Day 40 — RAG Evaluation

### Office

Study:

- retrieval quality
- precision/recall intuition
- hallucination
- relevance
- groundedness
- answer quality

### Home

Compare:

```text
LLM without RAG
vs
LLM with RAG
```

Use the same submissions.

Record whether RAG:

- improved relevance
- introduced noise
- missed useful context
- caused hallucination

---

## Day 41 — Empty Retrieval + Edge Cases

### Office

Study:

- no relevant result
- too many results
- duplicated chunks
- huge context
- corrupted code
- unsupported language

### Home

Handle:

```text
no retrieval
low similarity
oversized submission
unsupported language
empty source
```

Do not force irrelevant context into the prompt.

---

## Day 42 — Buffer / Review

Freeze the first RAG version.

---

# WEEK 7 — Production Integration

## Day 43 — Async AI Review

### Office

Study:

- synchronous vs asynchronous review
- queue architecture
- worker lifecycle
- job status

### Home

Implement:

```text
submission
 ↓
Node
 ↓
BullMQ
 ↓
AI review worker
 ↓
Python
```

---

## Day 44 — Failure Handling

### Office

Study:

- timeout
- retry
- exponential backoff
- transient vs permanent errors
- provider outage

### Home

Implement:

- HTTP timeout
- retry policy
- bounded retries
- failure state
- useful error logs

---

## Day 45 — Rate Limiting

### Office

Study:

- rate limiting
- backpressure
- concurrency
- provider quotas
- exponential backoff

### Home

Protect:

```text
AI endpoint
LLM calls
job creation
```

Avoid unlimited concurrent LLM requests.

---

## Day 46 — Logging + Observability

### Office

Study:

- structured logging
- correlation/request IDs
- job IDs
- latency
- error tracking
- metrics

### Home

Log:

```text
submission_id
job_id
request_id
model
retrieval_count
LLM latency
total latency
success/failure
```

Never log API keys or sensitive secrets.

---

## Day 47 — Full End-to-End

### Office

Trace the entire architecture manually.

### Home

Test:

```text
User submits code
 ↓
CodePerf submission
 ↓
AI job
 ↓
embedding/retrieval
 ↓
LLM
 ↓
review persistence
 ↓
Node response
```

Use a real CodePerf submission.

---

## Day 48 — Buffer / Debug

Focus on actual failures.

---

## Day 49 — Production Hardening

Review:

- timeouts
- retries
- idempotency
- authentication
- authorization
- validation
- size limits
- logging
- secrets

Fix the most important weaknesses.

---

# WEEK 8 — Frontend + Evaluation + Security + Final Polish

## Day 50 — Frontend Integration

### Office

Study the existing `SubmissionResultPage`.

Define frontend states:

```text
No review
 ↓
Queued
 ↓
Processing
 ↓
Completed
 ↓
Failed
```

### Home

Wire AI review API into the frontend.

---

## Day 51 — UX States

### Office

Study:

- loading states
- skeletons
- retry UX
- error UX
- polling vs refresh
- optimistic vs pessimistic UI

### Home

Implement:

- loading
- error
- retry
- processing state
- completed state

---

## Day 52 — Review Display

### Office

Design how AI feedback should be presented.

Recommended sections:

```text
Summary
Issues
Complexity
Suggestions
Strengths
Confidence / limitations
```

### Home

Polish `SubmissionResultPage`.

Make the review readable rather than dumping JSON.

---

## Day 53 — Evaluation Dataset

### Office

Study:

- golden dataset
- regression testing
- evaluation criteria
- hallucination checks
- consistency

### Home

Create a small CodePerf evaluation dataset:

```text
20–50 submissions
```

Track:

- expected issue
- AI detected?
- incorrect issue?
- useful suggestion?
- complexity correct?
- retrieved context useful?

This dataset becomes your regression suite.

---

## Day 54 — AI Security

### Office

Study:

- prompt injection
- untrusted code
- malicious input
- secret leakage
- context poisoning
- excessive token usage
- abuse/cost control

Important principle:

> Submitted code is untrusted input.

### Home

Add protections:

- submission size limits
- token/context limits
- strict prompt boundaries
- secret filtering where appropriate
- no execution of submitted code inside AI service
- provider key protection
- authorization checks

---

## Day 55 — Final Testing + Performance

### Office

Review:

```text
Correctness
Reliability
Security
Performance
Cost
UX
```

### Home

Run:

- unit tests
- API tests
- integration tests
- RAG tests
- failure tests
- multiple concurrent jobs
- large submission tests

Measure:

```text
queue latency
embedding latency
retrieval latency
LLM latency
total review latency
```

---

## Day 56 — Final Stabilization

### Home

Perform final cleanup:

- remove dead code
- improve naming
- improve errors
- clean configuration
- update README
- document architecture
- document environment variables
- document API contracts
- document local setup
- document known limitations

Create final architecture documentation.

Tag a stable milestone, for example:

```text
ai-review-v1
```

---

# Final Definition of Done

## Python

- [ ] Python fundamentals
- [ ] OOP
- [ ] exceptions
- [ ] virtual environment
- [ ] package management

## FastAPI

- [ ] routing
- [ ] Pydantic
- [ ] async
- [ ] errors
- [ ] project structure
- [ ] configuration
- [ ] Node integration

## LLM

- [ ] tokens
- [ ] context windows
- [ ] API calls
- [ ] model selection
- [ ] prompts
- [ ] structured output
- [ ] provider abstraction

## Embeddings

- [ ] embedding generation
- [ ] similarity
- [ ] model selection
- [ ] code embeddings
- [ ] metadata

## pgvector

- [ ] vector column
- [ ] similarity queries
- [ ] metadata filters
- [ ] HNSW/IVFFlat understanding
- [ ] indexing pipeline

## RAG

- [ ] code-aware chunking
- [ ] embeddings
- [ ] retrieval
- [ ] context injection
- [ ] generation
- [ ] empty retrieval handling
- [ ] RAG evaluation

## Production

- [ ] BullMQ
- [ ] async jobs
- [ ] retry
- [ ] timeout
- [ ] backoff
- [ ] rate limiting
- [ ] idempotency
- [ ] structured logging
- [ ] observability

## Security

- [ ] authentication/authorization
- [ ] input validation
- [ ] size limits
- [ ] prompt-injection awareness
- [ ] secret protection
- [ ] cost/token controls
- [ ] untrusted code handling

## Frontend

- [ ] API integration
- [ ] queued state
- [ ] loading state
- [ ] error state
- [ ] retry
- [ ] result UI

## Evaluation

- [ ] 20–50 real submissions
- [ ] baseline without RAG
- [ ] RAG comparison
- [ ] regression dataset
- [ ] hallucination checks
- [ ] latency measurements

---

# Recommended Daily Routine

## Office — 60–120 min

```text
20 min → concept
30 min → documentation/tutorial
20 min → notes
20 min → architecture thinking
10 min → write questions/confusions
```

No implementation required.

## Home — 90–180 min

```text
10 min → recall today's concept
60–120 min → CodePerf implementation
20 min → test/debug
10 min → commit + notes
```

Do not blindly copy code.

For every important component, be able to explain:

```text
Why does it exist?
What problem does it solve?
What happens when it fails?
What happens at scale?
What are its alternatives?
```

---

# Important Learning Rule

Do **not** turn this into a framework-copying exercise.

For example, before using a RAG library, understand:

```text
Embedding
    ↓
Vector DB
    ↓
Similarity search
    ↓
Retrieved chunks
    ↓
Prompt
    ↓
LLM
```

You should be capable of implementing that basic flow yourself.

Libraries can be introduced later when they provide real value.

---

# Milestones

### Milestone 1 — Day 14

```text
Python + FastAPI service
        ↕
     Node backend
```

### Milestone 2 — Day 28

```text
Code
 ↓
Embedding
 ↓
pgvector
 ↓
Retrieval
```

### Milestone 3 — Day 35

```text
Code
 ↓
LLM
 ↓
Structured Review
```

### Milestone 4 — Day 42

```text
Code
 ↓
Retrieval
 ↓
RAG
 ↓
Structured Review
```

### Milestone 5 — Day 49

```text
CodePerf
 ↓
BullMQ
 ↓
AI Service
 ↓
RAG
 ↓
Review
```

### Milestone 6 — Day 56

```text
Production-oriented AI Review System
```

---

# After Day 56

Only after the AI prototype is stable:

```text
Phase A
MySQL → PostgreSQL

Phase B
Production deployment

Phase C
Performance/cost optimization

Phase D
Advanced AI features
```

Possible later AI features:

- better code-aware retrieval
- AST-based chunking
- hybrid search
- reranking
- review history
- personalized feedback
- repository-level analysis
- multi-file reasoning
- evaluation dashboard
- model fallback
- caching
- streaming review
