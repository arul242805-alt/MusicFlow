# MusicFlow
MusicFlow is a React + Spring Boot music player with PostgreSQL. It uses custom Java DSA—Doubly Linked List, Stack, HashMap, and HashSet—to power playback queue, history, search, and favourites, with MP3 upload and browser audio playback.


# MusicFlow — Java DSA-Based Music Player

A full-stack web-based music player built with **React (frontend)** and **Java + Spring Boot (backend)**, backed by **PostgreSQL**, designed to demonstrate real-world applications of Data Structures & Algorithms (DSA).

Users can upload their own MP3 files, manage a playback queue, search songs, toggle favourites, view playback history, and navigate through music using custom Java DSA structures.

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React.js (Vite) + JavaScript |
| Routing | React Router DOM |
| Styling | Plain CSS (Dark Theme) |
| Backend | Java 25 (LTS) |
| Backend Framework | Spring Boot 4.0.11 |
| Database | PostgreSQL |
| ORM | Spring Data JPA / Hibernate |
| API Communication | REST (HTTP / JSON) |
| Music Playback | HTML5 Audio API |
| File Upload | Multipart Form Data + Local Disk Storage |
| Linting (Frontend) | Oxlint |
| Dev Tools | Spring Boot DevTools |
| Build Tool (Backend) | Maven Wrapper (`mvnw`) |
| IDE | VS Code |

---

## 🧠 DSA Concepts Implemented

All core DSA structures are **hand-written in Java** (no `java.util` collections used for queue/history/favourites):

| Data Structure | File | Responsibility | Key Complexity |
|---|---|---|---|
| **Doubly Linked List** | `dsa/DoublyLinkedList.java` | Music playback queue (next/previous navigation) | Next/Prev: O(1) |
| **Stack** | `dsa/PlaybackHistoryStack.java` | Recently played songs (LIFO, capped at 50) | Push/Pop/Peek: O(1) |
| **HashMap** | `dsa/SongHashMap.java` | Song lookup by ID / keyword search (DSA demo) | Lookup: O(1) avg |
| **HashSet** | `dsa/FavoriteSet.java` | Favourite songs (duplicate-free) | Add/Remove/Check: O(1) avg |

> In Phase 5.5, the live song catalog moved to **PostgreSQL via Spring Data JPA**. `SongHashMap` remains in the codebase as part of the DSA demonstration (used in Phase 2 and early search), while the DLL, Stack, and HashSet remain actively used in the live queue, history, and favourites features.

---

## ✅ Completed Work

### Phase 1: Environment & Project Setup
- Installed **Java JDK 25 LTS** (`jdk-25.0.5.1`), set `JAVA_HOME`, configured `Path`
- Verified `java -version` / `javac -version` → 25.0.5.1
- Installed **Node.js v24.19.0** and **npm 11.17.0**
- Scaffolded **React frontend** via Vite + configured Oxlint
- Generated **Spring Boot backend** (Spring Web + DevTools)
- Verified frontend on `:5173` and backend on `:8080`

### Phase 2: Java DSA Implementation
- `model/Song.java` — core song entity
- `dsa/DoublyLinkedList.java` — custom doubly linked list (add, remove, next, previous, current, wrap-around)
- `dsa/PlaybackHistoryStack.java` — custom LIFO stack with duplicate-suppression and 50-entry cap
- `dsa/SongHashMap.java` — custom HashMap wrapper for O(1) ID lookup + keyword search
- `dsa/FavoriteSet.java` — custom HashSet wrapper for duplicate-free favourites
- `DsaSanityTest.java` — standalone test verifying all 4 structures (passing output)

### Phase 3: React Frontend Development
- Spotify-style dark theme (`styles/App.css`, `styles/Player.css`)
- Layout components:
  - `Sidebar.jsx` — Home, Search, Playlists, Favourites, Upload
  - `Navbar.jsx` — top search bar (live + Enter search)
  - `MusicPlayer.jsx` — bottom sticky HTML5 audio player
  - `SongCard.jsx` — reusable song card with ❤️ favourite toggle
  - `QueuePanel.jsx` — right-side "Up Next" panel
  - `UploadSong.jsx` — multipart upload form
- Pages: `Home`, `Search`, `Playlist`, `Favorites`, `Upload`
- `App.jsx` with `BrowserRouter`, shared song/queue state

### Phase 4: REST API Integration
- Backend controllers:
  - `SongController` — list, search, get by ID, upload
  - `QueueController` — add, list, next, previous, play, current, remove
  - `HistoryController` — add, list
  - `FavoritesController` — add, remove, list
- `service/MusicService.java` — central coordinator over DLL, Stack, HashSet and JPA repository
- `repository/SongRepository.java` — Spring Data JPA repository
- Frontend `services/api.js` (`apiGet`, `apiPost`, `apiDelete`) and `services/musicService.js` wrappers
- `@CrossOrigin(origins = "http://localhost:5173")` for Vite dev server

### Phase 5: Music Playback (HTML5 Audio API)
- Real `<audio>` element inside `MusicPlayer.jsx`
- Play / Pause, seekable progress bar, volume slider
- Next / Previous wired to backend queue endpoints (with wrap-around)
- Auto-advance to next song when current ends
- Audio URLs resolved from backend `/uploads/...`

### Phase 5.5: PostgreSQL Database + MP3 Upload
- PostgreSQL `musicflow` database created
- Added dependencies: `spring-boot-starter-data-jpa`, `postgresql`
- `Song.java` converted to JPA `@Entity` (auto-generated ID)
- `SongRepository` converted to JPA interface with custom `searchByKeyword` query
- `FileStorageService` saves uploaded MP3s to `backend/uploads/` with UUID filenames
- `config/WebConfig.java` serves `/uploads/**` from disk
- `POST /api/songs/upload` (multipart) saves metadata to PostgreSQL + file to disk
- Upload UI (`UploadSong.jsx` + `Upload.jsx`) wired into sidebar and App
- Removed all 8 hardcoded songs and online audio URLs — **100% local + DB-driven**

### Phase 6: Bug Fixes & Feature Completion
- **Search box** — live debounced search + Enter navigation to `/search?q=...`
- **Search page** — queries backend `GET /api/songs/search?q=`
- **Favourites** — ❤️/🤍 toggle button on song cards; Favourites page lists/removes; synced with backend HashSet
- **Playlist / Queue page** — shows live backend queue (DLL contents), allows removing songs via `DELETE /api/queue/{id}`
- **Next / Previous fix** — `DoublyLinkedList.next()`/`previous()` wrap around; `MusicService.addToQueue()` auto-seeds the queue with all DB songs on first play and avoids duplicates
- Deleted unused `LocalMusic.jsx`
- Final end-to-end test verified: upload → PostgreSQL → disk → React → playback → queue navigation

---

## 🔌 REST API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/songs` | Get all songs from PostgreSQL |
| GET | `/api/songs/search?q=` | Search songs by title/artist |
| GET | `/api/songs/{id}` | Get single song by ID |
| POST | `/api/songs/upload` | Upload MP3 + metadata (multipart) |
| POST | `/api/queue/add` | Add song to queue (`{"songId": 1}`) |
| GET | `/api/queue` | Display current queue |
| POST | `/api/queue/next` | Move to next song (wrap-around) |
| POST | `/api/queue/previous` | Move to previous song (wrap-around) |
| POST | `/api/queue/play` | Set current song + record history |
| GET | `/api/queue/current` | Get currently playing song |
| DELETE | `/api/queue/{id}` | Remove song from queue |
| POST | `/api/history/add` | Add played song to history |
| GET | `/api/history` | Get playback history (newest first) |
| POST | `/api/favorites/add` | Add favourite |
| DELETE | `/api/favorites/{id}` | Remove favourite |
| GET | `/api/favorites` | Get favourite songs |

---

## 🗄️ Database Schema (`song` table)

Auto-generated by Hibernate (`spring.jpa.hibernate.ddl-auto=update`):

| Column | Type | Notes |
|---|---|---|
| `id` | SERIAL (PK) | Auto-generated |
| `title` | VARCHAR | Required |
| `artist` | VARCHAR | Required |
| `album` | VARCHAR | Optional |
| `audio_url` | VARCHAR | `/uploads/<uuid>_<filename>.mp3` |
| `duration_seconds` | INTEGER | Default 0 |

Uploaded MP3 files are stored in `backend/uploads/` (auto-created on startup) and served at `http://localhost:8080/uploads/<filename>`.

---

## 📁 Final Project Structure

```text
MusicFlow/
├── backend/
│   ├── src/main/java/com/musicflow/
│   │   ├── config/
│   │   │   └── WebConfig.java
│   │   ├── controller/
│   │   │   ├── FavoritesController.java
│   │   │   ├── HistoryController.java
│   │   │   ├── QueueController.java
│   │   │   └── SongController.java
│   │   ├── dsa/
│   │   │   ├── DoublyLinkedList.java
│   │   │   ├── FavoriteSet.java
│   │   │   ├── PlaybackHistoryStack.java
│   │   │   └── SongHashMap.java
│   │   ├── model/
│   │   │   └── Song.java
│   │   ├── repository/
│   │   │   └── SongRepository.java
│   │   ├── service/
│   │   │   ├── FileStorageService.java
│   │   │   └── MusicService.java
│   │   └── MusicflowApplication.java
│   ├── src/main/resources/
│   │   └── application.properties
│   ├── src/test/java/com/musicflow/
│   │   └── DsaSanityTest.java
│   ├── uploads/                     (auto-created; uploaded MP3s)
│   ├── pom.xml
│   ├── mvnw
│   └── mvnw.cmd
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── MusicPlayer.jsx
    │   │   ├── Navbar.jsx
    │   │   ├── QueuePanel.jsx
    │   │   ├── Sidebar.jsx
    │   │   ├── SongCard.jsx
    │   │   └── UploadSong.jsx
    │   ├── pages/
    │   │   ├── Favorites.jsx
    │   │   ├── Home.jsx
    │   │   ├── Playlist.jsx
    │   │   ├── Search.jsx
    │   │   └── Upload.jsx
    │   ├── services/
    │   │   ├── api.js
    │   │   └── musicService.js
    │   ├── styles/
    │   │   ├── App.css
    │   │   └── Player.css
    │   ├── App.jsx
    │   └── main.jsx
    ├── index.html
    ├── package.json
    └── vite.config.js
