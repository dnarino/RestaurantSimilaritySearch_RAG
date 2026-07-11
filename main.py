import json
import logging
from rich import print as rprint
from rich.table import Table
from lab_restaurant.parser import load_food_data
from lab_restaurant.database import DatabaseManager
from lab_restaurant.search import (
    populate_similarity_collection,
    perform_similarity_search,
    perform_filtered_similarity_search
)
logging.basicConfig(level=logging.INFO)
logger= logging.getLogger(__name__)
def print_results_table(results):
    """Renders similarity search results in a clean, professional terminal table."""
    table = Table(title="🍳 Search Results", show_header=True, header_style="bold magenta")
    table.add_column("Rank", style="dim", justify="center")
    table.add_column("Score", style="green", justify="right")
    table.add_column("Name", style="bold white")
    table.add_column("Cuisine", style="cyan")
    table.add_column("Calories", style="yellow")
    table.add_column("Description", style="dim", width=40)

    for idx, item in enumerate(results, start=1):
        score = f"{item['similarity_score']:.2%}"
        table.add_row(
            str(idx),
            score,
            item['food_name'],
            item['cuisine_type'],
            f"{item['food_calories_per_serving']} kcal",
            item['food_description'] if len(item['food_description']) < 40 else item['food_description'][:37] + "..."
        )
    rprint(table)

def main():
    try:
        db_manager = DatabaseManager()
        collection = db_manager.get_or_create_collection()
        # Check existing collection document count
        count = collection.count()
        logger.info(f"Current collection contains {count} documents.")
        if count == 0:
            logger.info("Collection is empty. Starting ingestion process...")
            food_items = load_food_data()
            if food_items:
                populate_similarity_collection(collection, food_items)
                logger.info(f"Ingestion complete. Total items in database: {collection.count()}")
            else:
                logger.error("No food data found. Aborting startup.")
                return

        rprint("\n[bold orange3]" + "="*60 + "[/]")
        rprint("[bold white]🍳 WELCOME TO THE RESTAURANT VECTOR SEARCH INTERACTIVE CLI 🍳[/]")
        rprint("[bold orange3]" + "="*60 + "[/]")
        rprint("[italic light_slate_grey]Type 'exit' or 'quit' to terminate the session.[/]\n")

        while True:
            query = input("🔍 Enter search query (e.g., 'sweet chocolate dessert'): ").strip()
            if not query:
                continue
            if query.lower() in ("exit", "quit"):
                rprint("[bold italic green]Exiting search session. Bon appétit![/]")
                break
            cuisine = input("🍝 Filter by Cuisine (press Enter to skip): ").strip() or None
            calories_raw = input("🔥 Max Calories limit (press Enter to skip): ").strip()
            max_calories = None
            if calories_raw:
                try:
                    max_calories = int(calories_raw)
                except ValueError:
                    rprint("[bold yellow]⚠️ Invalid format for calories. Skipping calorie filtering.[/]")

            rprint(f"\nSearching vector store for: '[cyan]{query}[/]'...")

            if cuisine or max_calories is not None:
                results = perform_filtered_similarity_search(
                    collection=collection,
                    query=query,
                    cuisine_filter=cuisine,
                    max_calories=max_calories
                )
            else:
                results = perform_similarity_search(
                    collection=collection,
                    query=query,
                )
            
            if not results:
                rprint("[bold red]❌ No matching records found.[/]\n")
            else:
                print_results_table(results)
                rprint("\n" + "-"*60 + "\n")

    except Exception as e:
        # Use logger.exception to print the full traceback of the warning/error
        logger.exception("An error occurred during initialization:")

if __name__ == "__main__":
    main()
