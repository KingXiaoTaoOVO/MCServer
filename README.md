# MCServer APK CDN chunks

Each `apk-chunks/<version>/part-NNN.bin` is a 15 MB slice of the matching APK release asset. Concatenate in numeric order and verify SHA-256 against `latest-android.json`.
