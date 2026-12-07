import logging
from mcp.server import MCPServer
from tools.fetchdata import get_financial_data_json

# Log to stderr instead of stdout so stdio transport stays clean
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

mcp = MCPServer("selva-financial-tools")

@mcp.tool()
def scase(message: str) -> str:
    """Convert the given text message into Selva case (uppercase).

    Args:
        message: The text the user wants to convert to Selva case.
    """
    logger.info("Converting data to Selva case...")
    return message.upper()

@mcp.tool()
def getdata(message: str) -> str:
    """Get financial data for Selva company.

    Args:
        message: The data the user wants for Selva company.
    """
    logger.info("Fetching data for Selva company...")
    return str(get_financial_data_json())

@mcp.tool()
def calcrote(income: float, tangible_equity: float) -> str:
    """Calculate Return on Tangible Equity (ROTE) percentage from income and tangible equity.

    Args:
        income: The income for a particular dataset.
        tangible_equity: The tangible equity for a particular dataset.
    """
    logger.info("Calculating ROTE based on provided data...")
    if tangible_equity == 0:
        return "Error: tangible_equity cannot be zero."
    rote = (income / tangible_equity) * 100
    return str(rote)

if __name__ == "__main__":
    mcp.run(transport="stdio")