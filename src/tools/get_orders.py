from langchain.tools import StructuredTool
from pydantic import BaseModel, Field
from src.services.order_service import get_orders

class GetOrdersInput(BaseModel):
    variables: dict = Field(..., description="Dictionary with search parameters")
    query: str = Field(..., description="Custom GraphQL query string")

def get_orders_wrapper(variables: dict = {}, query: str = None):
    # Ensure variables are in the correct format
    if "search" not in variables:
        variables = {"search": variables}
    # Add wildcard to the query if not present and if the query is not empty
    search_query = variables["search"].get("query", "")
    if search_query and not ("*" in search_query or "?" in search_query):
        # Add trailing wildcard for prefix match (e.g., END64*)
        variables["search"]["query"] = f"{search_query}*"
    return get_orders(variables, query)

get_order_custom_tool = StructuredTool(
    name="get_orders",
    func=get_orders_wrapper,
    args_schema=GetOrdersInput,
    description=(
        "Call this tool to fetch order details. You must use the VARIABLES TEMPLATE and QUERY TEMPLATE provided below. "
        "Do not change the structure of these templates. If the structure changes, validation errors will occur. "
        "Always update only the values inside the templates as needed based on the user's request.\n\n"
        "VARIABLES PARSING INSTRUCTIONS (for LLM or rules-based parser):\n"
        "- Parse the user's natural language request to extract relevant filters and pagination.\n"
        "- The 'filter' object inside variables['search'] can be dynamically constructed based on user input. Each filter field should directly correspond to a field that is indexed and supported by the Elasticsearch backend.\n"
        "- Only include filter fields that are valid and supported by the Elasticsearch mapping (e.g., country, status, marketIds, participantUserIds, property.address fields, etc.).\n"
        "- For country-based queries (e.g., 'orders from USA'), set variables['search']['filter']['property']['address']['country'] to the country value.\n"
        "- For result count (e.g., '3 orders'), set variables['search']['itemsPerPage'] to the requested number.\n"
        "- For file number or status queries, set variables['search']['query'] or variables['search']['filter']['displayStatuses'] as appropriate.\n"
        "- Always use the template structure below, updating only the necessary fields.\n\n"
        "VARIABLES TEMPLATE (always use this exact structure, just update values and add/remove filter fields as needed):\n"
        '{\n'
        '  "search": {\n'
        '    "query": "END6527461",\n'
        '    "filter": {\n'
        '      "displayStatuses": null,\n'
        '      "marketIds": null,\n'
        '      "participantUserIds": null,\n'
        '      "organizationIds": [1],\n'
        '      "includeAllOrderStatuses": true,\n'
        '      "escrowProductTypes": null,\n'
        '      "includeTest": false,\n'
        '      "property": {\n'
        '        "address": {\n'
        '          "country": null\n'
        '        }\n'
        '      }\n'
        '      // Add or remove filter fields dynamically as needed, ensuring they are valid Elasticsearch fields\n'
        '    },\n'
        '    "sort": {\n'
        '      "propertyName": "CREATED_ON",\n'
        '      "direction": "DESC"\n'
        '    },\n'
        '    "itemsPerPage": <number>,\n'
        '    "pageIndex": 0\n'
        '  }\n'
        '}\n\n'
        "For 'escrowProductTypes', the default value is null. If you provide a value, it must be one or more of: "
        '\"SALE_MORTGAGE\", \"PRELISTING\", \"SALE_CASH\", \"REFINANCE\", \"EQUITY\".\n'
        "For 'displayStatuses', the value must be either null or an array containing only any of: ['OPEN', 'CLOSED', 'CANCELLED'].\n"
        "----------------------------------------------------------------------------------------"
        "QUERY TEMPLATE (always use this exact structure, just update fields as needed):\n\n"
        'query searchTransactionsInTransactionsList($search: TransactionsMultiMarketSearchInput) {\n'
        '  searchTransactionsWithPagination(search: $search) {\n'
        '    items {\n'
        '      id\n'
        '      createdAt\n'
        '      fileNum\n'
        '      status\n'
        '      isTest\n'
        '      displayStatus\n'
        '      property {\n'
        '        address {\n'
        '          standardFormat\n'
        '          state\n'
        '          country\n'
        '          __typename\n'
        '        }\n'
        '        __typename\n'
        '      }\n'
        '      dates {\n'
        '        estimatedClosing\n'
        '        fileOpen\n'
        '        __typename\n'
        '      }\n'
        '      type\n'
        '      isPending\n'
        '      __typename\n'
        '    }\n'
        '    itemsPerPage\n'
        '    totalItems\n'
        '    pageIndex\n'
        '    currentItemCount\n'
        '    totalPages\n'
        '    __typename\n'
        '  }\n'
        '}\n\n'
        "FIELD GUIDELINES:\n"
        "- Always include 'fileNum' as it's the primary identifier\n"
        "- For addresses: Add 'property { address { standardFormat state country } }'\n"
        "- For status: Add 'status' and 'displayStatus'\n"
        "- For dates: Add 'dates { estimatedClosing fileOpen }'\n"
        "- For basic info: Add 'id', 'fileNum', 'status'\n\n"
        "USAGE EXAMPLES:\n"
        "get_orders(variables, query)\n\n"
        "The tool will return order details matching the criteria or an error if something went wrong."
    )
)
