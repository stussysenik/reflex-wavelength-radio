from typing import List, Tuple, Optional
import reflex as rx

from pydantic import BaseModel

class Track(BaseModel):
    title: str
    artist: str
    album: str
    duration: str
    bpm: float
    key: str
    date: str
    country: Tuple[float, float]
    deezerId: str
    soundcloudUrl: str
    
class Session(BaseModel):
    title: str
    tracks: List[Track]
    audioSrc: str

sessions_data: List[Session] = [
    Session(
        title="#1 MIC CHECK 1.. 2..",
        audioSrc="/audio/crc-10-21-2024-3.mp3", # Fallback or whatever
        tracks=[
            Track(title="Only Time", artist="Enya", album="A Day Without Rain", duration="03:38", bpm=83, key="5B", date="2024-10-06", country=(53.1424, -7.6921), deezerId="3135556", soundcloudUrl="https://soundcloud.com/enya/only-time"),
            Track(title="Fever Tree Emoji", artist="People Taking Pictures", album="For Meta Or For Worse", duration="01:53", bpm=80, key="4A", date="2024-10-06", country=(37.0902, -95.7129), deezerId="1234567", soundcloudUrl=""),
            Track(title="Gat Damn", artist="Freddie Gibbs & Madlib", album="Bandana", duration="02:50", bpm=85, key="2A", date="2024-10-06", country=(37.0902, -95.7129), deezerId="728877452", soundcloudUrl="https://soundcloud.com/gangstagibbs/gat-damn"),
            Track(title="Intro", artist="Bahamadia", album="Kollage", duration="00:50", bpm=141, key="1B", date="2024-10-06", country=(37.0902, -95.7129), deezerId="1234568", soundcloudUrl="https://soundcloud.com/bahamadia/intro"),
            Track(title="Aquamarie Luvs Ecstasy", artist="Amaarae", album="roses are red, tears...", duration="04:38", bpm=95, key="1B", date="2024-10-06", country=(7.9465, -1.0232), deezerId="1234569", soundcloudUrl="https://soundcloud.com/amaarae/aquamarie-luvs-ecstasy"),
            Track(title="New Level (feat. Future)", artist="A$AP Ferg", album="ALWAYS STRIVE AND PROSPER", duration="04:24", bpm=121, key="2A", date="2024-10-06", country=(37.0902, -95.7129), deezerId="121603222", soundcloudUrl="https://soundcloud.com/asapferg/new-level-feat-future-1"),
            Track(title="Charades", artist="Headie One & Fred again..", album="Charades - Single", duration="03:39", bpm=140, key="10A", date="2024-10-06", country=(53.3781, -1.4360), deezerId="1234575", soundcloudUrl="https://soundcloud.com/headieone/charades"),
            Track(title="Space Oddity", artist="David Bowie", album="Best of Bowie", duration="05:16", bpm=138, key="8A", date="2024-10-06", country=(53.3781, -1.4360), deezerId="3155498", soundcloudUrl="https://soundcloud.com/davidbowieofficial/space-oddity-1999-remastered"),
        ]
    ),
    Session(
        title="#2 MUSIC MAKES ME LOOSE CONTROL",
        audioSrc="",
        tracks=[
            Track(title="Home (Knee Deep Club Mix)", artist="Julie McKnight", album="Hercules & Love Affair", duration="9:14", bpm=125.4, key="5A", date="2024-10-14", country=(37.0902, -95.7129), deezerId="", soundcloudUrl="https://soundcloud.com/julie-mcknight-official/home-knee-deep-club-mix"),
            Track(title="Blind (Frankie Knuckles Remix)", artist="Hercules & Love Affair", album="", duration="7:52", bpm=124, key="7A", date="2024-10-14", country=(40.7128, -74.0060), deezerId="", soundcloudUrl="https://soundcloud.com/hercules-and-love-affair/blind-frankie-knuckles-remix"),
            Track(title="Little Things (Reimagined)", artist="Jorja Smith", album="", duration="3:15", bpm=134, key="1A", date="2024-10-14", country=(52.4862, -1.8904), deezerId="", soundcloudUrl="https://soundcloud.com/jorjasmith/jorja-smith-little-things-1"),
            Track(title="Everlong", artist="Foo Fighters", album="Greatest Hits", duration="4:09", bpm=79, key="10A", date="2024-10-14", country=(37.0902, -95.7129), deezerId="", soundcloudUrl="https://soundcloud.com/foofighters/everlong"),
            Track(title="Seoul in the Summer", artist="BTS", album="Seoul in the Summer - Single", duration="2:24", bpm=98, key="7A", date="2024-10-14", country=(37.5665, 126.9780), deezerId="", soundcloudUrl="https://soundcloud.com/justminmusic/seoul-in-the-summer"),
            Track(title="Lady (Hear Me Tonight)", artist="Modjo", album="Modjo (Remastered)", duration="5:07", bpm=126, key="3B", date="2024-10-14", country=(46.2276, 2.2137), deezerId="", soundcloudUrl="https://soundcloud.com/modjo-official/lady-hear-me-tonight-1"),
        ]
    ),
    Session(
        title='#3 "i got chocolate and i got cravings" 🍫',
        audioSrc="/audio/crc-10-21-2024-3.mp3",
        tracks=[
            Track(title="Titanium", artist="Dave", album="Titanium & Mercury...", duration="2:07", bpm=121, key="5A", date="2024-10-22", country=(51.5074, -0.1278), deezerId="", soundcloudUrl="https://soundcloud.com/santandave/titanium"),
            Track(title="Don't Rush (feat. Headie One)", artist="Young T & Bugsey", album="Plead The 5th", duration="3:27", bpm=108, key="12A", date="2024-10-22", country=(52.9548, -1.1581), deezerId="", soundcloudUrl="https://soundcloud.com/youngtbugsey/dont-rush-feat-headie-one"),
            Track(title="Cat Pack", artist="AJ Tracey", album="AJ Tracey (Deluxe)", duration="2:45", bpm=140, key="2A", date="2024-10-22", country=(51.5074, -0.1278), deezerId="", soundcloudUrl="https://soundcloud.com/ajtracey/cat-pack"),
            Track(title="Without Me", artist="Eminem", album="The Eminem Show (...", duration="4:50", bpm=112, key="6A", date="2024-10-22", country=(42.3314, -83.0458), deezerId="", soundcloudUrl=""),
            Track(title="Ni**as in Paris", artist="JAY-Z & Kanye West", album="Watch the Throne", duration="3:39", bpm=140, key="5A", date="2024-10-22", country=(40.7128, -74.0060), deezerId="", soundcloudUrl="https://soundcloud.com/lathan-pike/jay-z-kanye-west-niggas-in"),
        ]
    )
]
