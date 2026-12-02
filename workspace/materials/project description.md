recall at 5 and recall at 10

query in ground truth: what skills should be loaded
test query for rag system. rag system creates a list of related skills for us. if works well, then first skill is ground truth. recall at 1 is 100%

doesnt happen all the time.
good rag if ground truth skill is in top 5.

test it for all sample points in queries.

sample of 600-700 that are representative of whole data.

U map of the skill files. shows how related each skill is to each other.

ask llm to generate input queries. 

pick for different clusters to represent the real data.

script to generate golden dataset?

select 50 skills

generate u map for 600 samples (different groups), load json for all 600, use ali's script .

recall at 5, recall at 10



 Description
As the enterprise develops an increasing number of skills, users face growing difficulty identifying which skills are relevant to their needs. Each skill may include a description, intended use context, prerequisites, and other supporting information. Reviewing this information manually becomes increasingly time-consuming as the repository expands.
This use case will explore advanced retrieval and RAG techniques to ingest the enterprise skill repository and enable context-based search. Users would describe their task, business problem, or intended outcome in natural language, and the system would retrieve a set of relevant skills based on their documented capabilities and conditions for use.
The intended target is a large and growing repository of enterprise skills. The system should return a ranked set of relevant skills, together with concise explanations of their applicability and supporting references to the underlying skill documentation.
Motivation / Background
This use case supports the enterprise’s ongoing investment in developing and reusing skills. As the number of available skills grows, discovering existing capabilities becomes more difficult, potentially leading to underutilization, duplicated development effort, or selection of skills that do not adequately address a user’s task.
Keyword search may be insufficient when users describe their needs using terminology that differs from the skill documentation. Multiple skills may also have overlapping descriptions while differing in intended use, prerequisites, or limitations. Effective discovery therefore requires retrieval that considers the user’s context alongside the documented purpose and applicability of each skill.
An advanced RAG approach could reduce the effort required to navigate the repository, improve reuse of existing capabilities, and support skill discovery as the repository continues to grow. The project would also provide an opportunity to evaluate retrieval methods for matching natural-language needs to a changing catalog of enterprise capabilities.
Objectives/Outcomes
Compare retrieval approaches for context-based discovery across a large enterprise skill repository.
Evaluate advanced RAG for requests involving ambiguous terminology, overlapping capabilities, or multiple skill requirements.
Develop a pipeline to ingest and update skill documentation and return a ranked set of relevant skills with supporting evidence.
Evaluate retrieval relevance, coverage, ranking quality, and the accuracy of explanations.
Identify an approach that can scale as skills are added, updated, or retire

Is your proposed use case tied to a real business need or initiative within your organization?

Yes
Dataset Description
Internal or open source skill repository
Advanced RAG Solution Description

•Explore a multi-stage RAG approach combining repository ingestion, metadata enrichment, hybrid retrieval, contextual matching, and reranking. The system would interpret the user’s request, retrieve candidate skills using both semantic and keyword search, and assess their suitability against the user’s task and the skills’ documented conditions for use.
For complex requests, query decomposition could help identify skills relevant to different parts of the task. Retrieved documentation would ground concise explanations of why each skill is relevant, including applicable prerequisites or limitations. The approach would also explore mechanisms to keep the search index current as the repository changes and to indicate when no sufficiently relevant skill is available.
