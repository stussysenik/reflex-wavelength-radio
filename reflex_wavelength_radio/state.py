import reflex as rx
from typing import Optional, List, Dict, Any
from reflex_wavelength_radio.data import sessions_data, Session, Track
import plotly.graph_objects as go

class AppState(rx.State):
    current_session_index: int = 0
    selected_track: Optional[Track] = None
    view_mode: str = "map"
    is_playing: bool = False
    
    @rx.var
    def current_session(self) -> Session:
        return sessions_data[self.current_session_index]
        
    @rx.var
    def current_tracks(self) -> List[Track]:
        return self.current_session.tracks
        
    def set_session(self, index: int):
        self.current_session_index = max(0, min(index, len(sessions_data) - 1))
        
    def next_session(self):
        self.set_session(self.current_session_index + 1)
        
    def prev_session(self):
        self.set_session(self.current_session_index - 1)
        
    def select_track(self, track: Track):
        self.selected_track = track
        # Trigger DuckDB analytics log
        from reflex_wavelength_radio.analytics import AnalyticsEngine
        return AnalyticsEngine.log_play(track.title)
        
    def close_track_info(self):
        self.selected_track = None
        
    def set_view_mode(self, mode: str):
        self.view_mode = mode

    @rx.var
    def globe_fig(self) -> go.Figure:
        tracks = self.current_tracks
        lats = [t.country[0] for t in tracks]
        lons = [t.country[1] for t in tracks]
        texts = [f"{t.title} - {t.artist}" for t in tracks]
        
        fig = go.Figure(data=go.Scattergeo(
            lon = lons,
            lat = lats,
            text = texts,
            mode = 'markers+lines',
            marker = dict(
                size = 8,
                opacity = 0.8,
                reversescale = True,
                autocolorscale = False,
                symbol = 'circle',
                line = dict(
                    width=1,
                    color='rgba(102, 102, 102)'
                ),
                color = 'cyan',
            ),
            line = dict(width=1, color='rgba(255, 255, 255, 0.2)'),
        ))

        fig.update_layout(
            geo = dict(
                projection_type = 'orthographic',
                showcoastlines = True,
                coastlinecolor = "rgba(255, 255, 255, 0.2)",
                showland = True,
                landcolor = "rgba(10, 10, 20, 1.0)",
                showocean = True,
                oceancolor = "rgba(0, 0, 0, 1.0)",
                showlakes = False,
                showcountries = False,
                bgcolor = 'rgba(0,0,0,0)'
            ),
            margin=dict(l=0, r=0, t=0, b=0),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            showlegend=False
        )
        return fig
