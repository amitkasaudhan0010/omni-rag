from app.ingestion.types import DocumentElement


class StrategySelector:

    @staticmethod
    def select(
        element: DocumentElement,
        mode: str = "auto",
    ) -> str:

        if mode not in {
            "auto", "recursive", "parent_child"
        }:
            raise ValueError(
                f"Unknown chunking mode: {mode}"
            )

        if mode != "auto":
            return mode

        if element.element_type in {
            "table",
            "heading",
            "image",
            "chart",
        }:
            return "structured"

        if len(element.content) > 6000:
            return "parent_child"

        return "recursive"