from langchain.tools import StructuredTool
from pydantic import BaseModel, Field
from src.services.project_service import get_projects

class GetProjectsInput(BaseModel):
    variables: dict = Field(..., description="Dictionary with search parameters")
    query: str = Field(..., description="Custom GraphQL query string")

def get_projects_wrapper(variables: dict, query: str = None):
    # Ensure variables are in the correct format
    if "where" not in variables:
        variables = {"where": variables}
    return get_projects(variables, query)

get_projects_custom_tool = StructuredTool(
    name="get_projects",
    func=get_projects_wrapper,
    args_schema=GetProjectsInput,
    description=(
        "Call this tool to fetch project details. You can pass 2 arguments:\n"
        "1. variables (required): Dictionary with search parameters\n"
        "2. query (required): Custom GraphQL query string\n\n"
        "VARIABLES TEMPLATE (always use this exact structure, just update values):\n"
        '{\n'
        '  "where": {\n'
        '    "query": "",\n'
        '    "itemsPerPage": <number>,\n'
        '    "organizationIds": ["1"],\n'
        '    "pageNumber": 1,\n'
        '    "isTest": false,\n'
        '    "statuses": ["open", "cancelled"]\n'
        '  }\n'
        '}\n\n'
        "For 'statuses', the value must be an array containing any of: ['open', 'cancelled'].\n"
        "For 'organizationIds', use string values like [\"1\"].\n"
        "----------------------------------------------------------------------------------------"
        "QUERY TEMPLATE (select minimal fields based on user needs):\n\n"
        'query searchPortfolios($where: SearchPortfoliosInput!) {\n'
        '  searchPortfolios(where: $where) {\n'
        '    items {\n'
        '      id\n'
        '      name\n'
        '      groupNumber\n'
        '      status\n'
        '      client {\n'
        '        id\n'
        '        name\n'
        '        __typename\n'
        '      }\n'
        '      __typename\n'
        '    }\n'
        '    totalItems\n'
        '    nextPageToken\n'
        '    previousPageToken\n'
        '    __typename\n'
        '  }\n'
        '}\n\n'
        "EXAMPLE QUERIES:\n"
        "1. For BASIC INFO only:\n"
        'query searchPortfolios($where: SearchPortfoliosInput!) {\n'
        '  searchPortfolios(where: $where) {\n'
        '    items {\n'        '      groupNumber\n'
        '      name\n'
        '      status\n'
        '    }\n'
        '  }\n'
        '}\n\n'
        "2. For PROJECT with CLIENT only:\n"
        'query searchPortfolios($where: SearchPortfoliosInput!) {\n'
        '  searchPortfolios(where: $where) {\n'
        '    items {\n'
        '      name\n'
        '      groupNumber\n'
        '      status\n'
        '      client {\n'
        '        name\n'
        '      }\n'
        '    }\n'
        '  }\n'
        '}\n\n'
        "3. For STATUS queries only:\n"
        'query searchPortfolios($where: SearchPortfoliosInput!) {\n'
        '  searchPortfolios(where: $where) {\n'
        '    items {\n'
        '      name\n'
        '      groupNumber\n'
        '      status\n'
        '    }\n'
        '  }\n'
        '}\n\n'
        "4. For CLIENT NAME only:\n"
        'query searchPortfolios($where: SearchPortfoliosInput!) {\n'
        '  searchPortfolios(where: $where) {\n'
        '    items {\n'
        '      name\n'
        '      groupNumber\n'
        '      client {\n'
        '        name\n'
        '      }\n'
        '    }\n'
        '  }\n'
        '}\n\n'
        "FIELD GUIDELINES:\n"
        "- Always include 'groupNumber' as primary identifier\n"
        "- For basic info: Add 'id', 'name', 'status'\n"
        "- For client info: Add 'client { name }'\n"
        "- For status: Add 'groupNumber', 'status'\n"
        "- For client details: Add 'client { id name }'\n\n"
        "USAGE EXAMPLES:\n"
        "get_projects(variables, query)\n\n"
        "The tool will return project details matching the criteria or an error if something went wrong."
    )
)
