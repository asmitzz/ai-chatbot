import requests
import logging
import json
from src.utils.logger import configure_logger
from src.config.constants import AUTH_TOKEN

logger = configure_logger(name="get_orders_tool", level=logging.INFO)

def get_orders(variables, custom_query=None):
    url = "http://localhost:3000/verse-graphql"
  
    # Use custom query if provided, otherwise use default
    query = custom_query if custom_query else """
    query searchTransactionsInTransactionsList($search: TransactionsMultiMarketSearchInput) {
      searchTransactionsWithPagination(search: $search) {
        items {
          id
          createdAt
          fileNum
          status
          isTest
          displayStatus
          property {
            address {
              standardFormat
              state
              county
              __typename
            }
            __typename
          }
          dates {
            estimatedClosing
            fileOpen
            __typename
          }
          type
          isPending
          __typename
        }
        itemsPerPage
        totalItems
        pageIndex
        currentItemCount
        totalPages
        __typename
      }
    }
    """
    
    formatted_query = json.dumps(query, indent=2)
    logQuery = f"\033[32mUsing GraphQL query:\n{formatted_query}\033[0m"
    logger.info(logQuery)

    formatted_variables = json.dumps(variables, indent=2)
    logVariable = f"\033[34mFetching order details with variables:\n{formatted_variables}\033[0m"
    logger.info(logVariable)

    headers = {
        "Content-Type": "application/json",
        "authorization": f"Bearer {AUTH_TOKEN}"
    }

    try:
        response = requests.post(
            url,
            json={"query": query, "variables": variables},
            headers=headers
        )
        response.raise_for_status()
        logger.info(f"Order details fetched successfully.")
        return response.json()
    except Exception as e:
        logger.error(f"Error fetching order details: {e}")
        return {"error": str(e)}