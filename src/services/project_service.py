import requests
import logging
import json
from src.utils.logger import configure_logger
from src.config.constants import AUTH_TOKEN

logger = configure_logger(name="get_projects_tool", level=logging.INFO)

def get_projects(variables, custom_query=None):
    url = "http://localhost:3000/verse-graphql"
    
    # Use custom query if provided, otherwise use default
    query = custom_query if custom_query else """
    query searchPortfolios($where: SearchPortfoliosInput!) {
      searchPortfolios(where: $where) {
        items {
          id
          name
          groupNumber
          status
          client {
            id
            name
            __typename
          }
          __typename
        }
        totalItems
        nextPageToken
        previousPageToken
        __typename
      }
    }
    """
    
    formatted_query = json.dumps(query, indent=2)
    logQuery = f"\033[32mUsing GraphQL query:\n{formatted_query}\033[0m"
    logger.info(logQuery)

    formatted_variables = json.dumps(variables, indent=2)
    logVariable = f"\033[34mFetching project details with variables:\n{formatted_variables}\033[0m"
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
        logger.info(f"Project details fetched successfully. Status code: {response.status_code}")
        logger.debug(f"Response JSON: {response.json()}")
        return response.json()
    except Exception as e:
        logger.error(f"Error fetching project details: {e}")
        return {"error": str(e)}