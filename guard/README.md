# The leak guard

`shingles.bin` is the list of the leak guard of spec 08.6. The owner writes it with `taocp guard build` from the private book. Do not edit it by hand.

The book text is cut into words. LaTeX commands are removed, the letters are made lower case, and only the words of two letters or more are kept. Each run of 10 words is hashed with HMAC-SHA256 under a secret key, and the first 5 bytes of each hash are kept. The file is the 4 bytes `TGD1` and then the hashes in order. The key is a secret, so the list tells nothing about the text.

The workflow `guard` runs `taocp guard check` on the files that a pull request adds or changes. A file with more than 2 runs in the list fails, and the log gives the line numbers but no text. The other public repositories of the project download the list from this directory.

To build the list again, after a new printing or a new OCR run:

```sh
taocp guard build -book ../taocp-book -out guard/shingles.bin
```

The command needs the key in `TAOCP_GUARD_KEY`.
