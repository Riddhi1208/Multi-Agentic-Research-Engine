import asyncio

from workflow.research_workflow import (

    run_research_workflow
)


async def main():

    question = input(

        "Ask a question: "
    )

    result = await run_research_workflow(

        question
    )

    print("\n")

    print(result)


if __name__ == "__main__":

    asyncio.run(

        main()
    )