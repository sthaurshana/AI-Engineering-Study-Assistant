# RAG Evaluation Report
## Personality-Based AI Study Assistant with RAG

### 1. Introduction
The purpose of this evaluation is to measure how effectively the chatbot retrieves information from uploaded study notes and generates answers.

The evaluation was performed using RAGAS.

### 2. Testing Dataset
The chatbot was tested using five questions from Chapter 2: Cost Concept and Analysis.

Test questions:
1. What is fixed cost?
2. What is variable cost?
3. What is prime cost and what are its elements?
4. What is indirect cost?
5. What is non-manufacturing cost?

### 3. Evaluation Metrics and Results

| Metric | Score |
|---|---:|
| Faithfulness | 1.00 (100%) |
| Context Precision | 0.80 (80%) |
| Context Recall | 1.00 (100%) |

### 4. Result Analysis

**Faithfulness – 100%**

The generated answers were supported by the retrieved study notes.

**Context Precision – 80%**

Most of the retrieved information was relevant to the questions. Some retrieved information may not have been directly useful.

**Context Recall – 100%**

The retrieved information contained the required details for the reference answers in this evaluation.

### 5. Overall Findings
The evaluation indicates that the chatbot can retrieve relevant information from uploaded study notes and generate answers based on the retrieved context.

### 6. Limitations
- Only five questions were used for this evaluation.
- The evaluation used one study chapter.
- More testing is required with different subjects and larger PDFs.

### 7. Suggestions for Improvement
- Test the chatbot with more questions.
- Improve retrieval precision.
- Test with different engineering subjects.
- Support multiple PDF documents.
- Improve answer consistency and source references.

### 8. Conclusion
The RAG-based study assistant achieved 100% Faithfulness, 80% Context Precision, and 100% Context Recall in the initial evaluation. Further testing and improvements can make the system more reliable.