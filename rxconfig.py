import reflex as rx

config = rx.Config(
    app_name="reflex_wavelength_radio",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)