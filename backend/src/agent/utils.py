from typing import Any, Dict, List
from langchain_core.messages import AnyMessage, AIMessage, HumanMessage


def get_research_topic(messages: List[AnyMessage]) -> str:
    """
    Get the research topic from the messages.
    """
    # check if request has a history and combine the messages into a single string
    if len(messages) == 1:
        research_topic = messages[-1].content
    else:
        research_topic = ""
        for message in messages:
            if isinstance(message, HumanMessage):
                research_topic += f"User: {message.content}\n"
            elif isinstance(message, AIMessage):
                research_topic += f"Assistant: {message.content}\n"
    return research_topic


def resolve_urls(urls_to_resolve: List[Any], id: int) -> Dict[str, str]:
    """
    Create a map of long URLs to a short URL with a unique id for each url.
    Ensures each original URL gets a consistent shortened form while maintaining uniqueness.
    """
    prefix = "https://openai-search.cloud.com/id/"

    # Extract the URL string from each item.  Some objects expose the URL via a
    # ``web`` attribute with a ``uri`` property, while others might already be
    # strings.  The previous implementation accessed ``site.web.uri`` whenever a
    # ``web`` attribute was present which could raise an ``AttributeError`` when
    # ``web`` existed but lacked a ``uri`` attribute.  Here we guard against that
    # scenario and gracefully fall back to ``str(site)``.
    urls: List[str] = []
    for site in urls_to_resolve:
        web = getattr(site, "web", None)
        if web is not None and hasattr(web, "uri"):
            urls.append(web.uri)
        else:
            urls.append(str(site))

    # Map each unique URL to a sequential id so that duplicate URLs receive the
    # same shortened value without leaving gaps in the numbering.  The previous
    # logic used ``enumerate`` which produced numbers based on the original list
    # index; duplicates therefore resulted in non-sequential ids (e.g. 0 and 2
    # instead of 0 and 1).
    resolved_map: Dict[str, str] = {}
    for url in urls:
        if url not in resolved_map:
            resolved_map[url] = f"{prefix}{id}-{len(resolved_map)}"

    return resolved_map


def insert_citation_markers(text, citations_list):
    """
    Inserts citation markers into a text string based on start and end indices.

    Args:
        text (str): The original text string.
        citations_list (list): A list of dictionaries, where each dictionary
                               contains 'start_index', 'end_index', and
                               'segment_string' (the marker to insert).
                               Indices are assumed to be for the original text.

    Returns:
        str: The text with citation markers inserted.
    """
    # Sort citations by end_index in descending order.
    # If end_index is the same, secondary sort by start_index descending.
    # This ensures that insertions at the end of the string don't affect
    # the indices of earlier parts of the string that still need to be processed.
    sorted_citations = sorted(
        citations_list, key=lambda c: (c["end_index"], c["start_index"]), reverse=True
    )

    modified_text = text
    for citation_info in sorted_citations:
        # These indices refer to positions in the *original* text,
        # but since we iterate from the end, they remain valid for insertion
        # relative to the parts of the string already processed.
        end_idx = citation_info["end_index"]
        marker_to_insert = ""
        for segment in citation_info["segments"]:
            marker_to_insert += f" [{segment['label']}]({segment['short_url']})"
        # Insert the citation marker at the original end_idx position
        modified_text = (
            modified_text[:end_idx] + marker_to_insert + modified_text[end_idx:]
        )

    return modified_text


def get_citations(response, resolved_urls_map):
    """
    Extracts and formats citation information from an OpenAI model's response.

    This function processes search results to construct a list of citation objects.
    Each citation object includes the start and end indices of the text segment 
    it refers to, and a string containing formatted markdown links to the supporting sources.

    Args:
        response: The response object from the OpenAI model.
        resolved_urls_map: A dictionary mapping URLs to shortened versions.

    Returns:
        list: A list of dictionaries, where each dictionary represents a citation
              and has the following keys:
              - "start_index" (int): The starting character index of the cited
                                     segment in the original text. Defaults to 0
                                     if not specified.
              - "end_index" (int): The character index immediately after the
                                   end of the cited segment (exclusive).
              - "segments" (list[str]): A list of individual markdown-formatted
                                        links for each grounding chunk.
              - "segment_string" (str): A concatenated string of all markdown-
                                        formatted links for the citation.
              Returns an empty list if no valid candidates or grounding supports
              are found, or if essential data is missing.
    """
    citations = []

    # For OpenAI, citations would need to be handled differently
    # This is a simplified implementation that returns empty citations
    # In a real implementation, you would parse OpenAI's tool calling response
    # or implement your own citation tracking mechanism
    
    return citations
