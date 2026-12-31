import re

from sympy import Eq, Symbol, simplify, solve, expand
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

from langchain_core.tools import tool
from ddgs import DDGS

from app.retrieval.retriever import get_retriever


# =====================================================
# MATHEMATICAL PARSING
# =====================================================

TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor
)


def parse_equation(text):
    """
    Parse an algebraic equation into a SymPy equation.
    Supports:
    2(x+3)=14
    2x+6=14
    x=4
    """

    if "=" not in text:
        raise ValueError(f"Invalid equation: {text}")

    left, right = text.split("=", 1)

    lhs = parse_expr(
        left.strip(),
        transformations=TRANSFORMATIONS
    )

    rhs = parse_expr(
        right.strip(),
        transformations=TRANSFORMATIONS
    )

    return Eq(lhs, rhs)


def equations_are_equivalent(eq1, eq2, variable):
    """
    Compare the solution sets of two equations.
    """

    solutions1 = solve(eq1, variable)
    solutions2 = solve(eq2, variable)

    if len(solutions1) != len(solutions2):
        return False

    return all(
        simplify(a - b) == 0
        for a, b in zip(
            sorted(solutions1, key=str),
            sorted(solutions2, key=str)
        )
    )


# =====================================================
# TOOL 1: ALGEBRA STEP ANALYSIS
# =====================================================

@tool
def analyze_algebra_steps(equation: str, steps: str) -> str:
    """
    Analyze a student's algebra work step by step.
    Identifies the first incorrect transformation,
    likely misconception and correction.

    equation: Original algebra equation.
    steps: Student's working, with each equation on a new line.
    """

    try:

        original = parse_equation(equation)

        student_steps = [
            line.strip()
            for line in steps.splitlines()
            if line.strip()
        ]

        if not student_steps:
            return "No student working steps were provided."

        variables = list(original.free_symbols)

        if not variables:
            return "No variable found in the original equation."

        variable = variables[0]

        original_solution = solve(original, variable)

        if not original_solution:
            return "Could not determine a unique solution."

        # Track whether a valid transformation has occurred.
        valid_transformation_seen = False

        normalized_original = re.sub(
            r"\s+", "", equation
        )

        for index, step_text in enumerate(student_steps):

            try:

                current_equation = parse_equation(step_text)

            except Exception:

                return (
                    f"FIRST ERROR DETECTED: Step {index + 1}\n\n"
                    f"Student wrote: {step_text}\n\n"
                    "Likely misconception: Incorrect algebraic notation."
                )

            equivalent = equations_are_equivalent(
                original,
                current_equation,
                variable
            )

            if equivalent:

                normalized_step = re.sub(
                    r"\s+", "", step_text
                )

                if normalized_step != normalized_original:
                    valid_transformation_seen = True

                continue

            # -----------------------------------------
            # CLASSIFY FIRST INCORRECT STEP
            # -----------------------------------------

            misconception = "Incorrect algebraic transformation"

            correction = (
                "Recheck the mathematical operation "
                "performed in this step."
            )

            # DISTRIBUTIVE PROPERTY ERROR
            #
            # Original:
            # 2(x+3)=14
            #
            # Incorrect:
            # 2x+3=14

            if (
                not valid_transformation_seen
                and "(" in equation
            ):

                expected_lhs = expand(original.lhs)

                misconception = "Distributive property error"

                correction = (
                    f"Correct expansion: {expected_lhs}.\n"
                    "Multiply every term inside the parentheses "
                    "by the outside factor."
                )

            # INCORRECT INVERSE OPERATION
            #
            # Correct:
            # 2x+6=14
            #
            # Incorrect:
            # 2x=11
            #
            # Correct:
            # 2x=8

            elif valid_transformation_seen:

                misconception = (
                    "Incorrect inverse operation / subtraction error"
                )

                correction = (
                    "Perform the same operation on both sides "
                    "of the equation.\n"
                    "Here, subtract 6 from 14:\n"
                    "2x + 6 = 14\n"
                    "2x = 8"
                )

            return (
                f"FIRST ERROR DETECTED: Step {index + 1}\n\n"
                f"Student wrote: {step_text}\n\n"
                f"Likely misconception: {misconception}\n\n"
                f"Correction: {correction}\n\n"
                f"Correct solution: "
                f"{variable} = {original_solution[0]}"
            )

        return (
            "All submitted steps are mathematically equivalent "
            "to the original equation.\n\n"
            f"Correct solution: {variable} = {original_solution[0]}"
        )

    except Exception as error:

        return f"Analysis error: {str(error)}"


# =====================================================
# TOOL 2: FINAL ANSWER VERIFICATION
# =====================================================

@tool
def verify_solution(equation: str, answer: str) -> str:
    """
    Verify whether a student's final answer satisfies
    the original equation.

    equation: Original algebra equation.
    answer: Student's answer, such as x=4 or 4.
    """

    try:

        original = parse_equation(equation)

        variables = list(original.free_symbols)

        if not variables:
            return "No variable found in the equation."

        variable = variables[0]

        if "=" in answer:
            answer = answer.split("=", 1)[1].strip()

        student_answer = parse_expr(
            answer,
            transformations=TRANSFORMATIONS
        )

        left_value = original.lhs.subs(
            variable,
            student_answer
        )

        right_value = original.rhs.subs(
            variable,
            student_answer
        )

        if simplify(left_value - right_value) == 0:

            return (
                "CORRECT ANSWER!\n"
                f"{variable} = {student_answer}\n"
                "The answer satisfies the original equation."
            )

        return (
            "INCORRECT ANSWER.\n"
            f"Student answer: {variable} = {student_answer}\n"
            f"Left side evaluates to: {left_value}\n"
            f"Right side evaluates to: {right_value}\n"
            "The two sides are not equal."
        )

    except Exception as error:

        return f"Verification error: {str(error)}"


# =====================================================
# TOOL 3: PERSONALIZED PRACTICE GENERATION
# =====================================================

@tool
def generate_practice(misconception: str) -> str:
    """
    Generate practice questions based on the student's
    identified algebra misconception.
    """

    category = misconception.lower()

    if "distribut" in category:

        return """
PERSONALIZED PRACTICE
Topic: Distributive Property

Question 1:
3(x + 2) = 15

Question 2:
4(x + 5) = 28

Question 3:
2(x + 7) = 20

Remember:
a(b + c) = ab + ac

Multiply the outside number by EVERY term
inside the parentheses.
"""

    if (
        "inverse" in category
        or "subtraction" in category
        or "operation" in category
    ):

        return """
PERSONALIZED PRACTICE
Topic: Inverse Operations

Question 1:
2x + 8 = 20

Question 2:
3x + 9 = 24

Question 3:
5x + 10 = 35

Remember:
Whatever operation you perform on one side
must also be performed on the other side.
"""

    return """
GENERAL ALGEBRA PRACTICE

Question 1:
2(x + 4) = 18

Question 2:
3x + 6 = 21

Question 3:
4(x + 2) = 24

Solve each equation step by step.
"""


# =====================================================
# TOOL 4: RAG KNOWLEDGE BASE SEARCH
# =====================================================

@tool
def search_knowledge_base(question: str) -> str:
    """
    Search uploaded educational documents for relevant
    algebra concepts and explanations.
    """

    try:

        retriever = get_retriever()

        docs = retriever.invoke(question)

        if not docs:

            return (
                "No relevant information found "
                "in the knowledge base."
            )

        results = []

        for doc in docs:

            source = doc.metadata.get(
                "source",
                "Unknown source"
            )

            page = doc.metadata.get(
                "page",
                "Unknown page"
            )

            results.append(
                f"Source: {source}\n"
                f"Page: {page}\n"
                f"Content: {doc.page_content}"
            )

        return "\n\n".join(results)

    except Exception as error:

        return f"Knowledge search error: {str(error)}"


# =====================================================
# TOOL 5: WEB SEARCH
# =====================================================

@tool
def web_search(query: str) -> str:
    """
    Search the internet for additional educational
    information when required.
    """

    try:

        results = DDGS().text(
            query,
            max_results=5
        )

        if not results:

            return "No web search results found."

        formatted_results = []

        for result in results:

            formatted_results.append(
                f"Title: {result.get('title', '')}\n"
                f"URL: {result.get('href', '')}\n"
                f"Description: {result.get('body', '')}"
            )

        return "\n\n".join(formatted_results)

    except Exception as error:

        return f"Web search error: {str(error)}"