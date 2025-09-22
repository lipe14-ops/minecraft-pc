#!/bin/sh

cd ../compilador
./compilador.py algoritimo.masm saida.bin
cp saida.bin ../emulador
cd ../emulador
python3 emulador.py
