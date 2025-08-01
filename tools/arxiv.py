from smolagents.tools import Tool
import arxiv

class ArxivSearchTool(Tool):
    name = "arxiv_search"
    description = "Searches arXiv for recent academic papers and returns their titles, summaries, and URLs."
    inputs = {'query': {'type': 'string', 'description': 'The research topic or keyword to search for.'}}
    output_type = "string"

    def __init__(self, max_results: int = 10, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.max_results = max_results
        self.client = arxiv.Client(num_retries=3)

    def forward(self, query: str) -> str:
        try:
            search = arxiv.Search(
                query=query,
                max_results=self.max_results,
                sort_by=arxiv.SortCriterion.SubmittedDate,
                sort_order=arxiv.SortOrder.Descending
            )
            results = []
            for result in self.client.results(search):
                summary = result.summary.strip().replace("\n", " ")
                summary_sentences = summary.split('. ')
                short_summary = '. '.join(summary_sentences[:2]) + '.' if len(summary_sentences) > 1 else summary

                results.append(f"📌{result.title}\n {result.entry_id}\n {short_summary}\n")

            return "\n\n".join(results) if results else "No recent papers found for the given topic."
        except Exception as e:
            return f"Error while searching arXiv: {str(e)}"
