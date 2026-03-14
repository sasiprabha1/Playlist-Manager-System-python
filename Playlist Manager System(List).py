playlist = []

def add_song():
    song = input("Enter song name: ")
    playlist.append(song)
    print(song, "added to playlist")

def remove_song():
    song = input("Enter song name to remove: ")
    if song in playlist:
        playlist.remove(song)
        print(song, "removed from playlist")
    else:
        print("Song not found")

def show_playlist():
    if len(playlist) == 0:
        print("Playlist is empty")
    else:
        print("\nYour Playlist:")
        for i in range(len(playlist)):
            print(i+1, ".", playlist[i])

def play_song():
    if len(playlist) == 0:
        print("Playlist is empty")
    else:
        print("Now playing:", playlist[0])

while True:
    print("\n--- Playlist Manager ---")
    print("1. Add Song")
    print("2. Remove Song")
    print("3. Show Playlist")
    print("4. Play First Song")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_song()
    elif choice == 2:
        remove_song()
    elif choice == 3:
        show_playlist()
    elif choice == 4:
        play_song()
    elif choice == 5:
        print("Exiting Playlist Manager")
        break
    else:
        print("Invalid choice")
