"""Small display helpers for notebooks."""


def milestone(title, message=""):
    """Show a milestone banner at the end of a notebook section."""
    try:
        from html import escape

        from IPython.display import HTML, display

        display(HTML(
            # TDEI brand: success green on its tint, navy text, Montserrat title, Open Sans body
            "<div role='status' style='padding:16px 20px;border-radius:8px;background:#e6f4ea;"
            "border:1px solid #ceead6;border-left:6px solid #008000;color:#162848;'>"
            "<h3 style=\"margin:0 0 6px 0;font-family:Montserrat,'Open Sans',sans-serif;font-weight:700;"
            f"color:#162848;\">{escape(title)}</h3>"
            "<p style=\"margin:0;font-family:'Open Sans',sans-serif;font-size:14px;color:#162848;\">"
            f"{escape(message)}</p></div>"
        ))
    except ImportError:
        print(f"*** {title} *** {message}")
