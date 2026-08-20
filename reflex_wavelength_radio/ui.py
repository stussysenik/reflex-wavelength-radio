import reflex as rx
from reflex_wavelength_radio.state import AppState

def time_overlay() -> rx.Component:
    return rx.box(
        rx.text("NYC: 12:00 PM", font_weight="bold", color="white"),
        position="absolute",
        top="4",
        right="4",
        z_index="10",
        padding="4",
        bg="rgba(0,0,0,0.8)",
        border_radius="lg",
    )

def animated_wave() -> rx.Component:
    return rx.box(
        rx.link("radio.cooper.edu", href="https://radio.cooper.edu", color="white", _hover={"color": "#39FF14"}),
        position="absolute",
        bottom="4",
        right="4",
        z_index="10",
    )

def title_overlay() -> rx.Component:
    return rx.box(
        rx.text("DIGITAL LETTERS by", font_size="1rem"),
        rx.hstack(
            rx.text("W", color="green.400"),
            rx.text("A", color="blue.400"),
            rx.text("V", color="yellow.400"),
            rx.text("E", color="red.400"),
            rx.text("L", color="purple.400"),
            rx.text("E", color="pink.400"),
            rx.text("N", color="indigo.400"),
            rx.text("G", color="orange.400"),
            rx.text("T", color="teal.400"),
            rx.text("H", color="cyan.400"),
            rx.text(" radio", color="white", margin_left="2"),
            spacing="0",
        ),
        position="absolute",
        bottom="4",
        left="4",
        z_index="10",
        font_weight="900",
        font_size="2rem",
        color="white",
        text_transform="uppercase",
    )

def session_selector() -> rx.Component:
    return rx.hstack(
        rx.button("<", on_click=AppState.prev_session, bg="transparent", color="white", _hover={"color": "gray.300"}),
        rx.text(AppState.current_session.title, color="white", font_weight="bold", max_width="200px", truncate=True),
        rx.button(">", on_click=AppState.next_session, bg="transparent", color="white", _hover={"color": "gray.300"}),
        position="absolute",
        top="4",
        left="50%",
        transform="translateX(-50%)",
        z_index="10",
        bg="rgba(0,0,0,0.5)",
        padding="2",
        border_radius="lg",
        spacing="4",
        align_items="center",
    )

def track_info_dialog() -> rx.Component:
    return rx.cond(
        AppState.selected_track,
        rx.box(
            rx.button("X", on_click=AppState.close_track_info, position="absolute", top="2", right="2", bg="transparent", color="white"),
            rx.heading(AppState.selected_track.title, color="pink.300", size="4", margin_bottom="2"),
            rx.grid(
                rx.text(rx.text("artist: ", color="orange.400", as_="span"), AppState.selected_track.artist),
                rx.text(rx.text("album: ", color="orange.400", as_="span"), AppState.selected_track.album),
                rx.text(rx.text("bpm: ", color="orange.400", as_="span"), AppState.selected_track.bpm),
                rx.text(rx.text("key: ", color="orange.400", as_="span"), AppState.selected_track.key),
                columns="2",
                spacing="2",
                margin_bottom="4",
                font_size="sm",
            ),
            # In a real app we could use rx.audio to play local MP3s:
            # rx.audio(url="/assets/music.mp3", controls=True)
            rx.button(
                "Listen Locally (Demo)", 
                bg="#FF5500", 
                color="white", 
                border_radius="full",
                width="100%",
            ),
            position="fixed",
            bottom="20",
            left="4",
            z_index="50",
            bg="rgba(0,0,0,0.8)",
            color="white",
            padding="4",
            border_radius="lg",
            border="2px solid #00ff00",
            width="300px",
        )
    )
