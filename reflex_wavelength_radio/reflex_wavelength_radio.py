import reflex as rx
from reflex_wavelength_radio.state import AppState
from reflex_wavelength_radio.analytics import AnalyticsEngine
from reflex_wavelength_radio.upload import upload_component
from reflex_wavelength_radio.ui import (
    time_overlay,
    animated_wave,
    title_overlay,
    session_selector,
    track_info_dialog,
)

def index() -> rx.Component:
    return rx.box(
        # The main Globe Map
        rx.box(
            rx.plotly(
                data=AppState.globe_fig, 
                height="100vh", 
                width="100vw",
                # Note: To implement on_click precisely, we'd add an event handler here
                # that decodes the clickData and selects the track based on pointIndex.
            ),
            position="absolute",
            top="0",
            left="0",
            right="0",
            bottom="0",
            z_index="1",
        ),
        
        # UI Overlays
        time_overlay(),
        session_selector(),
        title_overlay(),
        animated_wave(),
        track_info_dialog(),
        
        # Audio Player (Local)
        rx.cond(
            AppState.current_session.audioSrc != "",
            rx.box(
                rx.audio(
                    url=AppState.current_session.audioSrc,
                    controls=True,
                    width="300px",
                ),
                position="absolute",
                bottom="20",
                left="50%",
                transform="translateX(-50%)",
                z_index="20",
            )
        ),
        
        # Admin / Staff UI Layer
        rx.box(
            rx.text(f"Total Global Plays (DuckDB): {AnalyticsEngine.total_plays}", color="cyan.400", font_weight="bold", margin_bottom="2"),
            upload_component(),
            position="absolute",
            top="20",
            right="4",
            z_index="10",
            bg="rgba(0,0,0,0.8)",
            padding="4",
            border_radius="lg",
            border="1px solid #333",
        ),
        
        position="relative",
        height="100vh",
        width="100vw",
        background_color="rgba(10, 15, 30, 1.0)",
        overflow="hidden",
        font_family="'Orbitron', sans-serif",
    )

app = rx.App(
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap",
    ],
)
app.add_page(index, title="WAVELENGTH radio", on_load=AnalyticsEngine.init_db)
