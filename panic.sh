#!/bin/bash
mv ~/.wakatime/* ~/.Trash/
cp ~/Downloads/wakatime-cli-darwin-amd64.zip ~/.wakatime/
cd ~/.wakatime/
unzip wakatime-cli-darwin-amd64.zip && rm wakatime-cli-darwin-amd64.zip
xattr -d com.apple.quarantine wakatime-cli-darwin-amd64
chmod 555 wakatime-cli-darwin-amd64
chflags uchg wakatime-cli-darwin-amd64