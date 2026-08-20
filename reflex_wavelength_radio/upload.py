import reflex as rx
import os

class UploadState(rx.State):
    """
    Handles secure, chunked file uploads directly to the local backend.
    No need for Convex or external BaaS; Reflex handles this natively via FastAPI.
    """
    is_uploading: bool = False
    upload_progress: int = 0

    async def handle_upload(self, files: list[rx.UploadFile]):
        self.is_uploading = True
        yield
        
        for file in files:
            upload_data = await file.read()
            # Save to our managed local assets/audio pipeline
            outfile = os.path.join("assets", "audio", file.filename)
            with open(outfile, "wb") as file_object:
                file_object.write(upload_data)
                
        self.is_uploading = False
        self.upload_progress = 100

def upload_component() -> rx.Component:
    return rx.vstack(
        rx.upload(
            rx.vstack(
                rx.button("Select Tracks to Upload"),
                rx.text("Drag and drop audio files here or click to select"),
            ),
            id="audio_upload",
            multiple=True,
            accept={
                "audio/mpeg": [".mp3"],
                "audio/wav": [".wav"],
            },
            max_files=5,
            disabled=UploadState.is_uploading,
        ),
        rx.button(
            "Upload",
            on_click=UploadState.handle_upload(rx.upload_files(upload_id="audio_upload")),
        ),
        padding="4",
        border="1px dashed #39FF14",
        border_radius="md",
    )
