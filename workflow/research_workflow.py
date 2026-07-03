from agent_framework import (
    WorkflowBuilder,
    AgentExecutor
)

from agents.query_classifier import (
    query_classifier_agent
)

from agents.retrieval_agent import (
    retrieval_agent
)

from agents.evidence_extractor import (
    evidence_extractor_agent
)

from agents.synthesis_agent import (
    synthesis_agent
)


# Wrap agents as executors
query_executor = AgentExecutor(
    query_classifier_agent
)

retrieval_executor = AgentExecutor(
    retrieval_agent
)

evidence_executor = AgentExecutor(
    evidence_extractor_agent
)

synthesis_executor = AgentExecutor(
    synthesis_agent
)


# Build workflow
builder = WorkflowBuilder(
    start_executor=query_executor,
    name="research_workflow"
)


#edges
builder.add_edge(query_executor, retrieval_executor)
builder.add_edge(retrieval_executor, evidence_executor)
builder.add_edge(evidence_executor, synthesis_executor)


# Compile workflow
research_workflow = builder.build()


# Runner
async def run_research_workflow(
    question: str
):

    result = await research_workflow.run(
        question
    )

    return result