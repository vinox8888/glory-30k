import hmac
import hashlib
import requests
import string
import random
import json
import time
import os
import uuid
import base64
import re
import threading
from datetime import datetime, timezone, timedelta
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, Optional, List, Any, Tuple

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

xAyOuBcUrReNtDiR = os.path.dirname(os.path.abspath(__file__))
xAyOuBaCcOuNtSfIlE = os.path.join(xAyOuBcUrReNtDiR, "accounts.json")
xAyOuBdEvIcEsFiLe = os.path.join(xAyOuBcUrReNtDiR, "devices.json")

class xAyOuBcOnFiG:
    xAyOuBaCcOuNtSfIlE = xAyOuBaCcOuNtSfIlE
    xAyOuBaPiHeXkEy = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
    xAyOuBaPiSeCrEtKeY = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
    xAyOuBaEsKeY = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
    xAyOuBaEsIv = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
    xAyOuBcLiEnTsEcReT = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
    xAyOuBaPpId = 100067
    xAyOuBrElEaSeVeR = "OB55"
    xAyOuBgAmEvErSiOn = "1.134.14"
    xAyOuBuNiTyVeRsIoN = "2018.4.12f1"
    xAyOuBaPiBaSe = "https://100067.connect.garena.com"
    xAyOuBmAjOrBaSe = "https://loginbp.ppmainecoonghj.com"
    xAyOuBoNlYrEgIoN = "ME"
    xAyOuBrEgIoNlAnG = {"ME": "ar"}
    xAyOuBaLiAsEs = {"ME": ["ME"]}
    xAyOuBbRaNd = "XcT xTeaM"
    xAyOuBpAsSwOrDpReFiX = "XcT_"
    xAyOuBnIcKpReFiX = "VINOX"

def _xAyOuBoNlYmE(xAyOuBrEgIoN=None):
    return "ME"


def _xAyOuBfAiLrEaSoN(xAyOuBsTeP, xAyOuBrEsPa=None, xAyOuBeXc=None):
    if xAyOuBeXc is not None:
        return f"{xAyOuBsTeP}: {type(xAyOuBeXc).__name__}: {xAyOuBeXc}"
    if xAyOuBrEsPa is not None:
        try:
            xAyOuBbOdY = xAyOuBrEsPa.text[:200] if hasattr(xAyOuBrEsPa, "text") else ""
        except Exception:
            xAyOuBbOdY = ""
        return f"{xAyOuBsTeP}: HTTP {getattr(xAyOuBrEsPa, 'status_code', '?')} {xAyOuBbOdY}"
    return f"{xAyOuBsTeP}: failed"


xAyOuBsKiLlHoMeR = 5506
xAyOuBaUtObIo = "[b][c]IG: [fc0f0f]@ZrZBaN [ffffff]| xAyOuB iS KinG"
xAyOuBcLaImAvAtAr = bytes.fromhex("27 D2 78 C5 57 91 4A 29 99 12 90 FC 2D C8 F6 D2")
xAyOuBcHoOsEpIc = bytes.fromhex("9B B7 A3 17 CD 23 52 54 FE D7 1E C2 EB A1 E7 18")

xAyOuBcOoKiEpOoL = [
    "datadome=y23Z3X17pgkMHEt5zY8dqxC6BIf7WJMgC0RXNbqifHT7t9zajKe_hegFb1Ie9_7JixXpz7FRGVodOn~mWPk_NrqIIhUOXDYqKOahzoRQcyEy77GWEMcdA9_MqPJeM5qv",
    "datadome=oYpIhVco_RFvLHe_T9KFd5wuY0gcQuNfrlt4rHJY5QOkwv4TGt8gPMK32MbHuBdzJyfXnXlfzNZT_2tHr2kys8AMYT2~T71QP1S78_7Pdx4JLOXdSrflPT6cOX2vsyJh",
]

xAyOuBfIeLd22 = bytes.fromhex(
    "4747524501010100620200001052aa0d669c6a368f08338060d2ee0690053af84a41edcd3558556ec10f24f4"
    "6c93ac64ca41a16732c46a2cb071246a79b8929032f9e1b6f4ef331bd53cabf29b09b97349a46e9863c0314e"
    "1a0d80819fef8aabf03876b3d037db354a7ccb5c1bce96411fb3753f6f50e44c69c4ed617fa30efb8ffc0517"
    "ff2f636739be1f304d999cfd6fd48bf69454199794c3dc88f55a4bdbd66534d5a061359cdfd1fb680cd37918"
    "df9fdb3cf7d80067b0a3506c90063cf62b2ccec11e23913a2fd7c4ef091331967bb518a5ad1e551146b90821"
    "be800883abadde39d6c80a5d798611466c748f075481806c5842ce45e6bd4e3368ec08fe2ec41ceb880cd862"
    "49eb71693f79f0bccf9e590c3fae12519fe08c7a1905d0927690109e0df28574bb14847225db1a59230e6662"
    "ed7730e15ff9a6c815cb41b420edeada735a4b03e181037c37c2c850257311df2f07b0a56e759372cbd0268e"
    "3f13a292ee4373e38ab5096e0342a5e0d7fec6da2bbc265d74baadd2b24ee4f74862f82c21d6694bac53f8ce"
    "80312a30068a6276a641c19b11d0305c6fe2f531ac7de578b29f543697f5c73663e6f23aa15277b6122dcd4d"
    "4171e38f9ac0b173f39c58416a16c5c1f4a35acd065ce78f449cf538a249339e763272d458e4ed86c976591a"
    "9c066b3a37111e44091eb6b5a795249f3e5145db022a6055f2cc675936391312f688f89627845df222a91156"
    "555225be36f9714a0ba50246d0f003bda3c9c1292ab73b4f79635ddd023218eda93a302d79e023404c143965"
    "44a930b98ed54771aca7fec10d095587685b473e81a9619764fad9256529dcd6e911f4f4629612287d4ee3ec"
    "5389f6ec4ec020b0e2aac017232a9197be9e46239ce690fe5d4872b2e98e651510c971667f3aca8b59f3e9d5"
    "0e43"
)

xAyOuBkEyStReAm = bytes([
    0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37, 0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37,
    0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37, 0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30
])

_xAyOuBsUp = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
        '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'}

_xAyOuBsAvElOcK = threading.Lock()
_xAyOuBvCcAcHe: Dict[str, Tuple[str, str, str, str]] = {}

def xAyOuBeNcOdEvArInT(xAyOuBna: int) -> bytes:
    if xAyOuBna < 0:
        return b""
    xAyOuBrEs = bytearray()
    while True:
        xAyOuBb = xAyOuBna & 0x7F
        xAyOuBna >>= 7
        if xAyOuBna:
            xAyOuBrEs.append(xAyOuBb | 0x80)
        else:
            xAyOuBrEs.append(xAyOuBb)
            break
    return bytes(xAyOuBrEs)

def xAyOuBdEcOdEvArInT(data: bytes, xAyOuBoFfSeT: int) -> Tuple[Optional[int], int]:
    xAyOuBrEsUlT = 0
    xAyOuBsHiFt = 0
    while xAyOuBoFfSeT < len(data):
        xAyOuBb = data[xAyOuBoFfSeT]
        xAyOuBoFfSeT += 1
        xAyOuBrEsUlT |= (xAyOuBb & 0x7F) << xAyOuBsHiFt
        if not (xAyOuBb & 0x80):
            return xAyOuBrEsUlT, xAyOuBoFfSeT
        xAyOuBsHiFt += 7
        if xAyOuBsHiFt > 64:
            return None, xAyOuBoFfSeT
    return None, xAyOuBoFfSeT

def xAyOuBcReAtEpRoTo(xAyOuBfIeLdS: Dict[Any, Any]) -> bytes:
    xAyOuBbUf = bytearray()
    for xAyOuBfN in sorted(int(k) for k in xAyOuBfIeLdS.keys()):
        xAyOuBva = xAyOuBfIeLdS[xAyOuBfN] if xAyOuBfN in xAyOuBfIeLdS else xAyOuBfIeLdS.get(str(xAyOuBfN))
        if xAyOuBva is None:
            continue
        if isinstance(xAyOuBva, bool):
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT((xAyOuBfN << 3) | 0))
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT(int(xAyOuBva)))
        elif isinstance(xAyOuBva, int):
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT((xAyOuBfN << 3) | 0))
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT(xAyOuBva))
        elif isinstance(xAyOuBva, str):
            xAyOuBeNc = xAyOuBva.encode("utf-8")
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT((xAyOuBfN << 3) | 2))
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT(len(xAyOuBeNc)))
            xAyOuBbUf.extend(xAyOuBeNc)
        elif isinstance(xAyOuBva, (bytes, bytearray)):
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT((xAyOuBfN << 3) | 2))
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT(len(xAyOuBva)))
            xAyOuBbUf.extend(xAyOuBva)
        elif isinstance(xAyOuBva, dict):
            xAyOuBsUb = xAyOuBcReAtEpRoTo(xAyOuBva)
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT((xAyOuBfN << 3) | 2))
            xAyOuBbUf.extend(xAyOuBeNcOdEvArInT(len(xAyOuBsUb)))
            xAyOuBbUf.extend(xAyOuBsUb)
    return bytes(xAyOuBbUf)

def xAyOuBeNcRyPtAeS(xAyOuBrAw: bytes) -> bytes:
    return AES.new(xAyOuBcOnFiG.xAyOuBaEsKeY, AES.MODE_CBC, xAyOuBcOnFiG.xAyOuBaEsIv).encrypt(pad(xAyOuBrAw, AES.block_size))

def _xAyOuBeXtRaCtRaWfIeLdS(data: bytes) -> dict:
    xAyOuBrEsUlT = {}
    xAyOuBoFfSeT = 0
    xAyOuBdAtAlEn = len(data)
    while xAyOuBoFfSeT < xAyOuBdAtAlEn:
        xAyOuBhEaDeRa, xAyOuBoFfSeT = xAyOuBdEcOdEvArInT(data, xAyOuBoFfSeT)
        if xAyOuBhEaDeRa is None:
            break
        xAyOuBfN = xAyOuBhEaDeRa >> 3
        xAyOuBwT = xAyOuBhEaDeRa & 0x7
        if xAyOuBwT == 0:
            xAyOuBva, xAyOuBoFfSeT = xAyOuBdEcOdEvArInT(data, xAyOuBoFfSeT)
            if xAyOuBva is not None:
                xAyOuBrEsUlT[xAyOuBfN] = xAyOuBva
        elif xAyOuBwT == 2:
            xAyOuBlEnGtH, xAyOuBoFfSeT = xAyOuBdEcOdEvArInT(data, xAyOuBoFfSeT)
            if xAyOuBlEnGtH is None or xAyOuBoFfSeT + xAyOuBlEnGtH > xAyOuBdAtAlEn:
                break
            xAyOuBrEsUlT[xAyOuBfN] = bytes(data[xAyOuBoFfSeT:xAyOuBoFfSeT + xAyOuBlEnGtH])
            xAyOuBoFfSeT += xAyOuBlEnGtH
        elif xAyOuBwT == 1:
            xAyOuBoFfSeT += 8
        elif xAyOuBwT == 5:
            xAyOuBoFfSeT += 4
        else:
            break
    return xAyOuBrEsUlT

def _xAyOuBdEcOdEpB(data: bytes) -> dict:
    xAyOuBrEsUlT = {}
    xAyOuBoFfSeT = 0
    xAyOuBdAtAlEn = len(data)
    while xAyOuBoFfSeT < xAyOuBdAtAlEn:
        xAyOuBhEaDeRa, xAyOuBoFfSeT = xAyOuBdEcOdEvArInT(data, xAyOuBoFfSeT)
        if xAyOuBhEaDeRa is None:
            break
        xAyOuBfN = xAyOuBhEaDeRa >> 3
        xAyOuBwT = xAyOuBhEaDeRa & 0x7
        if xAyOuBwT == 0:
            xAyOuBva, xAyOuBoFfSeT = xAyOuBdEcOdEvArInT(data, xAyOuBoFfSeT)
            if xAyOuBva is not None:
                xAyOuBrEsUlT[xAyOuBfN] = xAyOuBva
        elif xAyOuBwT == 2:
            xAyOuBlEnGtH, xAyOuBoFfSeT = xAyOuBdEcOdEvArInT(data, xAyOuBoFfSeT)
            if xAyOuBlEnGtH is None or xAyOuBoFfSeT + xAyOuBlEnGtH > xAyOuBdAtAlEn:
                break
            xAyOuBvAlUe = data[xAyOuBoFfSeT:xAyOuBoFfSeT + xAyOuBlEnGtH]
            xAyOuBoFfSeT += xAyOuBlEnGtH
            try:
                xAyOuBsa = xAyOuBvAlUe.decode("utf-8")
                xAyOuBrEsUlT[xAyOuBfN] = xAyOuBsa if xAyOuBsa else xAyOuBvAlUe.hex()
            except UnicodeDecodeError:
                xAyOuBnEsTeD = _xAyOuBdEcOdEpB(xAyOuBvAlUe)
                xAyOuBrEsUlT[xAyOuBfN] = xAyOuBnEsTeD if xAyOuBnEsTeD else xAyOuBvAlUe.hex()
        elif xAyOuBwT == 1:
            xAyOuBoFfSeT += 8
        elif xAyOuBwT == 5:
            xAyOuBoFfSeT += 4
        else:
            break
    return xAyOuBrEsUlT

def _xAyOuBmAkEsEsSiOn() -> requests.Session:
    xAyOuBsa = requests.Session()
    xAyOuBsa.verify = False
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
    xAyOuBr = Retry(total=0, connect=0, read=0, redirect=0, status=0, backoff_factor=0.0)
    xAyOuBaD = HTTPAdapter(max_retries=xAyOuBr, pool_connections=20, pool_maxsize=40)
    xAyOuBsa.mount("https://", xAyOuBaD)
    xAyOuBsa.mount("http://", xAyOuBaD)
    return xAyOuBsa

def _xAyOuBcHeCkVeRsIoN(xAyOuBrEgIoN: str = "ME") -> Tuple[str, str, str, str]:
    xAyOuBrEg = _xAyOuBoNlYmE(xAyOuBrEgIoN)
    if xAyOuBrEg in _xAyOuBvCcAcHe:
        return _xAyOuBvCcAcHe[xAyOuBrEg]
    lang = xAyOuBcOnFiG.xAyOuBrEgIoNlAnG.get(xAyOuBrEg, "ar")
    xAyOuBuRla = (
        f"https://version.ggwhitehawk.com/live/ver.php?version={xAyOuBcOnFiG.xAyOuBgAmEvErSiOn}&lang={lang}"
        f"&device=android&channel=android&appstore=googleplay&region={xAyOuBrEg}"
        f"&whitelist_version=1.3.0&whitelist_sp_version=1.0.0"
    )
    try:
        xAyOuBr = requests.get(xAyOuBuRla, timeout=12, verify=False)
        if xAyOuBr.status_code == 200:
            xAyOuBj = xAyOuBr.json()
            xAyOuBsU = (xAyOuBj.get("server_url") or "").strip().rstrip("/")
            if xAyOuBsU:
                xAyOuBrEl = xAyOuBj.get("latest_release_version") or xAyOuBcOnFiG.xAyOuBrElEaSeVeR
                xAyOuBrV = xAyOuBj.get("remote_version") or xAyOuBcOnFiG.xAyOuBgAmEvErSiOn
                xAyOuBgOpS = [xAyOuBu.strip().rstrip("/") for xAyOuBu in xAyOuBj.get("gop_url", "").split(";") if xAyOuBu.strip()]
                xAyOuBgOp1 = xAyOuBgOpS[0] if xAyOuBgOpS else xAyOuBcOnFiG.xAyOuBaPiBaSe
                _xAyOuBvCcAcHe[xAyOuBrEg] = (xAyOuBrEl, xAyOuBrV, xAyOuBsU, xAyOuBgOp1)
                return _xAyOuBvCcAcHe[xAyOuBrEg]
    except Exception:
        pass
    _xAyOuBvCcAcHe[xAyOuBrEg] = (xAyOuBcOnFiG.xAyOuBrElEaSeVeR, xAyOuBcOnFiG.xAyOuBgAmEvErSiOn, xAyOuBcOnFiG.xAyOuBmAjOrBaSe, xAyOuBcOnFiG.xAyOuBaPiBaSe)
    return _xAyOuBvCcAcHe[xAyOuBrEg]

def _xAyOuBrAnDoMiP(xAyOuBrEgIoN: str = "ME") -> str:
    xAyOuBaa, xAyOuBb = random.choice([(185, 93), (185, 220), (94, 200), (86, 51), (213, 42), (188, 54)])
    return f"{xAyOuBaa}.{xAyOuBb}.{random.randint(1, 254)}.{random.randint(2, 253)}"

def _xAyOuBrAnDoMuA(xAyOuBrEgIoN: str = "ME", xAyOuBaPpV: str = xAyOuBcOnFiG.xAyOuBgAmEvErSiOn) -> str:
    xAyOuBdEv = random.choice(["SM-A057F", "SM-A546B", "Xiaomi Redmi Note 12"])
    return f"GarenaMSDK/4.0.44({xAyOuBdEv} ;Android 13;ar;ME;app {xAyOuBaPpV} 2019118525;)"

def xAyOuBbUiLdLoGiNaNdDaTaPaYlOaDs(
    xAyOuBaCcEsStOkEn: str, xAyOuBoPeNiDa: str, xAyOuBpLaTfOrM: Any = 4, xAyOuBgAmEvErSiOna: str = xAyOuBcOnFiG.xAyOuBgAmEvErSiOn,
    xAyOuBlAnGcOdE: str = "en", xAyOuBrEgIoN: str = "ME", xAyOuBcLiEnTiP: Optional[str] = None,
    xAyOuBdEvIcEiD: Optional[str] = None, xAyOuBdEvIcEpRoFiLe: Optional[Dict[str, Any]] = None
) -> Tuple[bytes, bytes]:
    xAyOuBrEg = _xAyOuBoNlYmE(xAyOuBrEgIoN)
    xAyOuBtS = datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d %H:%M:%S")
    xAyOuBrAnDiP = xAyOuBcLiEnTiP or _xAyOuBrAnDoMiP(xAyOuBrEg)
    xAyOuBrAnDaDiD = xAyOuBdEvIcEiD or f"Google|{uuid.uuid4()}"
    xAyOuBcOrE: Dict[int, Any] = {}
    xAyOuBcOrE.update({
            3: xAyOuBtS, 4: "free fire", 5: 1, 7: xAyOuBgAmEvErSiOna or "1.132.21",
            8: "Android OS 13 / API-33 (SM-A057F/A057FXXS6CXE1)",
            9: "Handheld", 10: "airtel", 11: "CarrierDataNetwork",
            12: 1610, 13: 720, 14: "272", 15: "ARM64 FP ASIMD AES | 5606 | 8",
            16: 7659, 17: "Adreno (TM) 610",
            18: "OpenGL ES 3.2 V@0615.98 (GIT@0c393b63cf, I94e2bd5684, 1746191168) (Date:05/02/25)",
            19: xAyOuBrAnDaDiD, 20: xAyOuBrAnDiP, 21: "en", 22: str(xAyOuBoPeNiDa), 23: "8",
            24: "Handheld", 25: "samsung SM-A057F", 26: "ME", 29: str(xAyOuBaCcEsStOkEn),
            30: 1, 41: "airtel", 42: "2G", 57: "7428b253defc164018c604a1ebbfebdf",
            60: 105308, 61: 77339, 62: 2425, 64: 77467, 65: 105308, 66: 77467, 67: 105308,
            73: 2,
            74: "/data/app/~~vedwAbbHwtiShSYZg7WYSg==/com.dts.freefireme-wUl0d9zHDdl9ByuesHW2xQ==/lib/arm64",
            76: 1,
            77: "b8e0cd5e295eee42f5860d3c86e483dd|/data/app/~~vedwAbbHwtiShSYZg7WYSg==/com.dts.freefireme-wUl0d9zHDdl9ByuesHW2xQ==/base.apk",
            78: 3, 79: 2, 81: "64", 83: "2019121229", 85: 3, 86: "OpenGLES2",
            87: 4095, 88: 8, 90: "Dubai", 91: "DU", 92: 8275, 93: "android",
            94: "KqsHTykz1XBsfccARJSxYfdKw6dK6AInm/WiC1b9HlKGY07MKTY1Ox4IlqPSh0HL7zhh8rOXQaA5iQO8RQnaFYqWqVMogItwQCHAtpYtwIyhWJzQ",
            95: 111207, 96: '{"cur_rate":[60,90,120],"support_etc2":false}', 97: 1, 99: "4", 100: "4",
            102: bytes.fromhex("4a00124f025c0f0231"), 103: 1, 104: 44246, 105: 1,
            106: "https://dl.aw.freefiremobile.com/live/ABHotUpdates/|https://core-aw.freefiremobile.com/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066",
            107: "1.7808b26c4b1c200c",
        })
    xAyOuBeNc = xAyOuBeNcRyPtAeS(xAyOuBcReAtEpRoTo(xAyOuBcOrE))
    return xAyOuBeNc, xAyOuBeNc

def _xAyOuBeXtRaCtMaJoRlOgIn(xAyOuBmLrEsP: bytes) -> Optional[dict]:
    if not xAyOuBmLrEsP or len(xAyOuBmLrEsP) <= 32:
        return None
    xAyOuBcAnDs = [xAyOuBmLrEsP[64:], xAyOuBmLrEsP] if (len(xAyOuBmLrEsP) > 64 and xAyOuBmLrEsP[0] != 0x0a) else [xAyOuBmLrEsP, xAyOuBmLrEsP[64:]]
    for xAyOuBcAnD in xAyOuBcAnDs:
        if not xAyOuBcAnD:
            continue
        xAyOuBrF = _xAyOuBeXtRaCtRaWfIeLdS(xAyOuBcAnD)
        xAyOuBjB = xAyOuBrF.get(8)
        if isinstance(xAyOuBjB, bytes) and len(xAyOuBjB) > 50:
            xAyOuBuB = xAyOuBrF.get(10)
            xAyOuBaK = xAyOuBrF.get(22)
            xAyOuBiV = xAyOuBrF.get(23)
            xAyOuBsT = xAyOuBrF.get(21)
            return {
                "account_id": xAyOuBrF.get(1) if isinstance(xAyOuBrF.get(1), int) else None,
                "jwt": xAyOuBjB.decode("utf-8", "ignore"),
                "url": xAyOuBuB.decode("utf-8", "ignore") if isinstance(xAyOuBuB, bytes) else None,
                "aes_ak": bytes(xAyOuBaK).hex() if isinstance(xAyOuBaK, (bytes, bytearray)) and len(xAyOuBaK) == 16 else "",
                "iv_i": bytes(xAyOuBiV).hex() if isinstance(xAyOuBiV, (bytes, bytearray)) and len(xAyOuBiV) == 16 else "",
                "server_time": int(xAyOuBsT) if isinstance(xAyOuBsT, int) else int(time.time()),
            }
    return None

def _xAyOuBcLiEnThEaDeRs(xAyOuBjWt: str, xAyOuBsUrL: str, xAyOuBrElVeR: str) -> dict:
    xAyOuBhOsTa = xAyOuBsUrL.replace("https://", "").replace("http://", "").split("/")[0]
    return {
        "authorization": f"Bearer {xAyOuBjWt}",
        "x-ga": "v1 1",
        "content-type": "application/x-www-form-urlencoded",
        "accept-encoding": "deflate, gzip",
        "releaseversion": str(xAyOuBrElVeR),
        "user-agent": "UnityPlayer/2022.3.47f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "accept": "*/*",
        "x-unity-version": "2022.3.47f1",
        "host": xAyOuBhOsTa,
    }

def _xAyOuBaCtIvAtEpRoFiLe(xAyOuBsEsSiOn: requests.Session, xAyOuBjWt: str, xAyOuBsUrL: str, xAyOuBrElVeR: str) -> Tuple[bool, bool, bool]:
    xAyOuBhDrS = _xAyOuBcLiEnThEaDeRs(xAyOuBjWt, xAyOuBsUrL, xAyOuBrElVeR)
    xAyOuBhOk = xAyOuBbNoK = xAyOuBbOk = False
    try:
        xAyOuBr1 = xAyOuBsEsSiOn.post(f"{xAyOuBsUrL}/GiveAccountNewbieRoles", headers=xAyOuBhDrS, data=xAyOuBeNcRyPtAeS(xAyOuBcReAtEpRoTo({1: 1})), timeout=15, verify=False)
        xAyOuBhOmErFiElDs = {
            1: {1: 102000037},
            2: {1: 102000037, 2: 50462976, 3: 414929892933512066, 4: 0},
            6: {1: {1: 1, 2: 102000037, 3: {1: 3, 2: xAyOuBsKiLlHoMeR}, 6: "PRESET 1", 7: 1}},
            11: 1,
        }
        xAyOuBr2 = xAyOuBsEsSiOn.post(f"{xAyOuBsUrL}/SelectPresetLoadout", headers=xAyOuBhDrS, data=xAyOuBeNcRyPtAeS(xAyOuBcReAtEpRoTo(xAyOuBhOmErFiElDs)), timeout=15, verify=False)
        xAyOuBhOk = (xAyOuBr1.status_code == 200 and xAyOuBr2.status_code == 200)

        xAyOuBrB1 = xAyOuBsEsSiOn.post(f"{xAyOuBsUrL}/ClaimAvatarProficiencyAward", headers=xAyOuBhDrS, data=xAyOuBcLaImAvAtAr, timeout=15, verify=False)
        xAyOuBrB2 = xAyOuBsEsSiOn.post(f"{xAyOuBsUrL}/ChooseHeadPic", headers=xAyOuBhDrS, data=xAyOuBcHoOsEpIc, timeout=15, verify=False)
        xAyOuBbNoK = (xAyOuBrB1.status_code == 200 and xAyOuBrB2.status_code == 200)

        xAyOuBbH = dict(xAyOuBhDrS)
        xAyOuBbH["user-agent"] = "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)"
        xAyOuBbH["x-unity-version"] = "2018.4.12f1"
        xAyOuBbH["x-ga-sv"] = str(int(time.time()))
        xAyOuBrBiO = xAyOuBsEsSiOn.post(f"{xAyOuBsUrL}/UpdateSocialBasicInfo", headers=xAyOuBbH, data=xAyOuBeNcRyPtAeS(xAyOuBcReAtEpRoTo({2: 17, 8: xAyOuBaUtObIo, 9: 1})), timeout=15, verify=False)
        xAyOuBbOk = (xAyOuBrBiO.status_code == 200)
    except Exception:
        pass
    return xAyOuBhOk, xAyOuBbNoK, xAyOuBbOk

def _xAyOuBsAvEaCcOuNtReCoRd(xAyOuBrEcOrD: dict, xAyOuBdEvEnTrY: dict, xAyOuBuIda: str, xAyOuBoPeNiDa: str, xAyOuBoUtPuTfIlEnAmE: Optional[str] = None) -> None:
    xAyOuBtArGeTfIlE = xAyOuBoUtPuTfIlEnAmE or xAyOuBcOnFiG.xAyOuBaCcOuNtSfIlE
    with _xAyOuBsAvElOcK:
        xAyOuBeXiStInG = []
        if os.path.exists(xAyOuBtArGeTfIlE):
            try:
                with open(xAyOuBtArGeTfIlE, "r", encoding="utf-8") as xAyOuBf:
                    xAyOuBd = json.load(xAyOuBf)
                    if isinstance(xAyOuBd, list):
                        xAyOuBeXiStInG = xAyOuBd
            except Exception:
                xAyOuBeXiStInG = []
        if not any(str(xAyOuBaa.get("uid")) == str(xAyOuBuIda) for xAyOuBaa in xAyOuBeXiStInG):
            xAyOuBeXiStInG.append(xAyOuBrEcOrD)
            xAyOuBtMp = xAyOuBtArGeTfIlE + ".tmp"
            with open(xAyOuBtMp, "w", encoding="utf-8") as xAyOuBf:
                json.dump(xAyOuBeXiStInG, xAyOuBf, indent=2, ensure_ascii=False)
            os.replace(xAyOuBtMp, xAyOuBtArGeTfIlE)

        xAyOuBdEvS = {}
        if os.path.exists(xAyOuBdEvIcEsFiLe):
            try:
                with open(xAyOuBdEvIcEsFiLe, "r", encoding="utf-8") as xAyOuBf:
                    xAyOuBd = json.load(xAyOuBf)
                    if isinstance(xAyOuBd, dict):
                        xAyOuBdEvS = xAyOuBd
            except Exception:
                xAyOuBdEvS = {}
        xAyOuBdEvS[str(xAyOuBuIda)] = xAyOuBdEvEnTrY
        xAyOuBdEvS[str(xAyOuBoPeNiDa)] = xAyOuBdEvEnTrY
        xAyOuBtMpD = xAyOuBdEvIcEsFiLe + ".tmp"
        with open(xAyOuBtMpD, "w", encoding="utf-8") as xAyOuBf:
            json.dump(xAyOuBdEvS, xAyOuBf, indent=2)
        os.replace(xAyOuBtMpD, xAyOuBdEvIcEsFiLe)

class xAyOuBaCcOuNtGeNeRaToR:
    xAyOuBlAsTeRrOr: str = ""
    xAyOuBlAsTsTeP: str = ""

    @classmethod
    def _xAyOuBfAiL(cls, xAyOuBsTeP, xAyOuBrEsPa=None, xAyOuBeXc=None):
        cls.xAyOuBlAsTsTeP = xAyOuBsTeP
        cls.last_error = _xAyOuBfAiLrEaSoN(xAyOuBsTeP, xAyOuBrEsPa=xAyOuBrEsPa, xAyOuBeXc=xAyOuBeXc)
        print(f"[GEN FAIL] {cls.last_error}", flush=True)
        return None

    @classmethod
    def xAyOuBcReAtEoNe(
        cls,
        xAyOuBrEgIoN: str = "ME",
        xAyOuBpReFiX: str = "VINOX",
        xAyOuBsEsSiOn: Optional[requests.Session] = None,
        xAyOuBcUsToMpAsSwOrD: Optional[str] = None,
        xAyOuBoUtPuTfIlEnAmE: Optional[str] = None,
        xAyOuBaCtIvEmOdE: bool = True,
    ) -> Optional[Dict[str, Any]]:
        xAyOuBrEg = _xAyOuBoNlYmE(xAyOuBrEgIoN)
        xAyOuBlAnGrEg = xAyOuBcOnFiG.xAyOuBrEgIoNlAnG.get(xAyOuBrEg, "ar")
        xAyOuBaLiAsEsa = xAyOuBcOnFiG.xAyOuBaLiAsEs.get(xAyOuBrEg, [xAyOuBrEg])
        xAyOuBrElVeR, xAyOuBrEmOtEv, xAyOuBmAjOrBaSea, xAyOuBaPiBaSea = _xAyOuBcHeCkVeRsIoN(xAyOuBrEg)
        xAyOuBcLiEnTvEr = xAyOuBrEmOtEv or xAyOuBcOnFiG.xAyOuBgAmEvErSiOn
        xAyOuBsEsS = xAyOuBsEsSiOn or _xAyOuBmAkEsEsSiOn()
        xAyOuBoWnSeSsIoN = xAyOuBsEsSiOn is None

        try:
            xAyOuBdIgItS = "".join(random.choice(string.digits) for _ in range(6))
            xAyOuBcLeAnPfX = (xAyOuBpReFiX or "VINOX").strip().rstrip("_")
            name = f"{xAyOuBcLeAnPfX}{''.join(_xAyOuBsUp[xAyOuBc] for xAyOuBc in xAyOuBdIgItS)}"
            xAyOuBpAsSwOrD = xAyOuBcUsToMpAsSwOrD or f"XCTxTraM_{''.join(random.choice(string.ascii_letters + string.digits) for _ in range(8))}"
            xAyOuBuA = _xAyOuBrAnDoMuA(xAyOuBrEg, xAyOuBcLiEnTvEr)
            xAyOuBdEvId = f"02-{uuid.uuid4()}"

            xAyOuBrEgPaYlOaD = '{"app_id":100067,"client_type":2,"password":"%s","source":2}' % xAyOuBpAsSwOrD
            xAyOuBaPiHoSt = xAyOuBaPiBaSea.replace("https://", "").replace("http://", "").split("/")[0]
            xAyOuBrH = {
                "Connection": "Keep-Alive",
                "Accept": "application/json",
                "Accept-Encoding": "gzip",
                "Content-Type": "application/json; charset=utf-8",
                "Host": xAyOuBaPiHoSt,
                "User-Agent": xAyOuBuA,
                "Cookie": random.choice(xAyOuBcOoKiEpOoL),
                "Authorization": f"Signature {hmac.new(xAyOuBcOnFiG.xAyOuBaPiSeCrEtKeY.encode(), xAyOuBrEgPaYlOaD.encode(), hashlib.sha256).hexdigest()}",
            }
            xAyOuBuIda = None
            for _xAyOuBaTt in range(3):
                xAyOuBr = xAyOuBsEsS.post(f"{xAyOuBaPiBaSea}/api/v2/oauth/guest:register", headers=xAyOuBrH, data=xAyOuBrEgPaYlOaD, timeout=30, verify=False)
                if xAyOuBr.status_code == 200:
                    xAyOuBj = xAyOuBr.json()
                    if xAyOuBj.get("code") == 0 and xAyOuBj.get("data", {}).get("uid"):
                        xAyOuBuIda = xAyOuBj["data"]["uid"]
                        break
                    return cls._xAyOuBfAiL("guest:register", xAyOuBrEsPa=xAyOuBr)
                if xAyOuBr.status_code in (429, 500, 502, 503):
                    time.sleep(1.0 * (_xAyOuBaTt + 1))
                    continue
                return cls._xAyOuBfAiL("guest:register", xAyOuBrEsPa=xAyOuBr)
            if not xAyOuBuIda:
                return cls._xAyOuBfAiL("guest:register: no uid after 3 attempts")

            xAyOuBtOkPaYlOaD = (
                '{"client_id":100067,"client_secret":"%s","client_type":2,'
                '"device_id":"%s","password":"%s","response_type":"token","uid":%s}'
            ) % (xAyOuBcOnFiG.xAyOuBcLiEnTsEcReT, xAyOuBdEvId, xAyOuBpAsSwOrD, xAyOuBuIda)
            xAyOuBtH = dict(xAyOuBrH)
            xAyOuBtH["Authorization"] = f"Signature {hmac.new(xAyOuBcOnFiG.xAyOuBaPiSeCrEtKeY.encode(), xAyOuBtOkPaYlOaD.encode(), hashlib.sha256).hexdigest()}"
            for _xAyOuBaTt in range(3):
                xAyOuBr = xAyOuBsEsS.post(f"{xAyOuBaPiBaSea}/api/v2/oauth/guest/token:grant", headers=xAyOuBtH, data=xAyOuBtOkPaYlOaD, timeout=30, verify=False)
                if xAyOuBr.status_code == 200:
                    xAyOuBj = xAyOuBr.json()
                    if xAyOuBj.get("code") == 0 and xAyOuBj.get("data", {}).get("access_token"):
                        break
                    return cls._xAyOuBfAiL("guest token:grant", xAyOuBrEsPa=xAyOuBr)
                if xAyOuBr.status_code in (429, 500, 502, 503):
                    time.sleep(1.0 * (_xAyOuBaTt + 1))
                    continue
                return cls._xAyOuBfAiL("guest token:grant", xAyOuBrEsPa=xAyOuBr)
            else:
                return cls._xAyOuBfAiL("guest token:grant: no token after 3 attempts")
            xAyOuBj = xAyOuBr.json()
            xAyOuBaCcEsStOkEn = xAyOuBj["data"]["access_token"]
            xAyOuBoPeNiDa = xAyOuBj["data"]["open_id"]

            xAyOuBf14 = bytes(ord(xAyOuBc) ^ xAyOuBkEyStReAm[xAyOuBi % 32] for xAyOuBi, xAyOuBc in enumerate(xAyOuBoPeNiDa))
            xAyOuBmReGpRoTo = xAyOuBcReAtEpRoTo({
                1: name, 2: xAyOuBaCcEsStOkEn, 3: xAyOuBoPeNiDa, 5: 102000007, 6: 4, 7: 1,
                13: 1, 14: xAyOuBf14, 15: xAyOuBlAnGrEg, 16: 1, 22: xAyOuBfIeLd22,
            })
            xAyOuBmH = {
                "User-Agent": f"UnityPlayer/{xAyOuBcOnFiG.xAyOuBuNiTyVeRsIoN} (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
                "Accept-Encoding": "deflate, gzip",
                "X-GA-SV": str(int(time.time())),
                "Authorization": f"Bearer {xAyOuBaCcEsStOkEn}",
                "X-GA": "v1 1",
                "ReleaseVersion": str(xAyOuBrElVeR),
                "Content-Type": "application/octet-stream",
                "X-Unity-Version": xAyOuBcOnFiG.xAyOuBuNiTyVeRsIoN,
            }
            xAyOuBr = xAyOuBsEsS.post(f"{xAyOuBmAjOrBaSea}/MajorRegister", headers=xAyOuBmH, data=xAyOuBeNcRyPtAeS(xAyOuBmReGpRoTo), timeout=30, verify=False)
            if xAyOuBr.status_code != 200:
                return cls._xAyOuBfAiL("MajorRegister", xAyOuBrEsPa=xAyOuBr)

            xAyOuBuSeDiP = _xAyOuBrAnDoMiP(xAyOuBrEg)
            xAyOuBeNcLoGiN, _ = xAyOuBbUiLdLoGiNaNdDaTaPaYlOaDs(
                xAyOuBaCcEsStOkEn, xAyOuBoPeNiDa, 4, xAyOuBcLiEnTvEr, xAyOuBlAnGrEg, xAyOuBrEg, xAyOuBcLiEnTiP=xAyOuBuSeDiP
            )
            xAyOuBr = xAyOuBsEsS.post(f"{xAyOuBmAjOrBaSea}/MajorLogin", headers=xAyOuBmH, data=xAyOuBeNcLoGiN, timeout=30, verify=False)
            if xAyOuBr.status_code != 200:
                return cls._xAyOuBfAiL("MajorLogin", xAyOuBrEsPa=xAyOuBr)

            xAyOuBpArSeD = _xAyOuBeXtRaCtMaJoRlOgIn(xAyOuBr.content)
            if xAyOuBpArSeD and xAyOuBpArSeD.get("jwt"):
                xAyOuBtOkEn = xAyOuBpArSeD["jwt"]
                xAyOuBsUrL = xAyOuBpArSeD.get("url")
                xAyOuBaCcId = xAyOuBpArSeD.get("account_id")
                xAyOuBaEsAkHeX = xAyOuBpArSeD.get("aes_ak", "")
                xAyOuBiViHeX = xAyOuBpArSeD.get("iv_i", "")
                xAyOuBsErVeRtS = xAyOuBpArSeD.get("server_time") or int(time.time())
            else:
                xAyOuBma = re.search(rb"eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+", xAyOuBr.content)
                if not xAyOuBma:
                    return None
                xAyOuBtOkEn = xAyOuBma.group(0).decode("utf-8", errors="ignore")
                xAyOuBsUrL = None
                xAyOuBaCcId = None
                xAyOuBaEsAkHeX = ""
                xAyOuBiViHeX = ""
                xAyOuBsErVeRtS = int(time.time())

            if not xAyOuBsUrL:
                xAyOuBcHoSeN = None
                xAyOuBcHhDr = dict(xAyOuBmH)
                xAyOuBcHhDr["Authorization"] = f"Bearer {xAyOuBtOkEn}"
                for xAyOuBrEgTrY in xAyOuBaLiAsEsa:
                    xAyOuBcReNc = xAyOuBeNcRyPtAeS(xAyOuBcReAtEpRoTo({1: xAyOuBrEgTrY}))
                    xAyOuBcR = xAyOuBsEsS.post(f"{xAyOuBmAjOrBaSea}/ChooseRegion", headers=xAyOuBcHhDr, data=xAyOuBcReNc, timeout=30, verify=False)
                    if xAyOuBcR.status_code == 200:
                        xAyOuBcHoSeN = xAyOuBrEgTrY
                        break
                if not xAyOuBcHoSeN:
                    return cls._xAyOuBfAiL("ChooseRegion: ME rejected by login server")
                time.sleep(0.15)
                xAyOuBr2 = xAyOuBsEsS.post(f"{xAyOuBmAjOrBaSea}/MajorLogin", headers=xAyOuBmH, data=xAyOuBeNcLoGiN, timeout=30, verify=False)
                xAyOuBp2 = _xAyOuBeXtRaCtMaJoRlOgIn(xAyOuBr2.content) if xAyOuBr2.status_code == 200 else None
                if xAyOuBp2 and xAyOuBp2.get("url"):
                    xAyOuBtOkEn = xAyOuBp2.get("jwt") or xAyOuBtOkEn
                    xAyOuBsUrL = xAyOuBp2["url"]
                    xAyOuBaCcId = xAyOuBp2.get("account_id") or xAyOuBaCcId
                    xAyOuBaEsAkHeX = xAyOuBp2.get("aes_ak") or xAyOuBaEsAkHeX
                    xAyOuBiViHeX = xAyOuBp2.get("iv_i") or xAyOuBiViHeX
                    xAyOuBsErVeRtS = xAyOuBp2.get("server_time") or xAyOuBsErVeRtS
                else:
                    return cls._xAyOuBfAiL("MajorLogin retry: no server URL returned")

            if not xAyOuBsUrL or "login" in xAyOuBsUrL.lower():
                xAyOuBsUrL = "https://clientbp.ppmainecoonghj.com"
            if not xAyOuBsUrL.startswith(("http://", "https://")):
                xAyOuBsUrL = "https://" + xAyOuBsUrL
            xAyOuBsUrL = xAyOuBsUrL.rstrip("/")

            xAyOuBgLdHdR = dict(xAyOuBmH)
            xAyOuBgLdHdR["Authorization"] = f"Bearer {xAyOuBtOkEn}"
            xAyOuBgR = xAyOuBsEsS.post(f"{xAyOuBsUrL}/GetLoginData", headers=xAyOuBgLdHdR, data=xAyOuBeNcLoGiN, timeout=30, verify=False)
            if xAyOuBgR.status_code != 200 or not xAyOuBgR.content:
                return cls._xAyOuBfAiL("GetLoginData", xAyOuBrEsPa=xAyOuBgR)

            xAyOuBlD = None
            for xAyOuBoFf in [0, 64, 48, 32, 80, 16, 128, 8, 96]:
                if xAyOuBoFf >= len(xAyOuBgR.content):
                    continue
                xAyOuBc = _xAyOuBdEcOdEpB(xAyOuBgR.content[xAyOuBoFf:])
                if xAyOuBc and len(xAyOuBc) >= 3:
                    xAyOuBlD = xAyOuBc
                    break
            if not xAyOuBlD:
                return cls._xAyOuBfAiL("GetLoginData: unparsable response")

            xAyOuBlEvEl = int(xAyOuBlD.get(6, 1) or 1)
            xAyOuBeXp = int(xAyOuBlD.get(7, 0) or 0)
            xAyOuBaCcId = xAyOuBaCcId or xAyOuBlD.get(1) or xAyOuBlD.get(5)
            if not xAyOuBaCcId:
                try:
                    xAyOuBpBpArT = xAyOuBtOkEn.split(".")[1]
                    xAyOuBdJ = json.loads(base64.urlsafe_b64decode(xAyOuBpBpArT + "=" * (-len(xAyOuBpBpArT) % 4)))
                    xAyOuBaCcId = xAyOuBdJ.get("account_id") or xAyOuBdJ.get("external_id") or xAyOuBdJ.get("uid")
                except Exception:
                    xAyOuBaCcId = None
            if not xAyOuBaCcId:
                return cls._xAyOuBfAiL("GetLoginData: no account_id")

            xAyOuBfUnCaDdRs = xAyOuBlD.get(14) if isinstance(xAyOuBlD.get(14), str) and ":" in str(xAyOuBlD.get(14)) else "202.81.106.94:39699"
            xAyOuBiNfOaDdRs = xAyOuBlD.get(32) if isinstance(xAyOuBlD.get(32), str) and ":" in str(xAyOuBlD.get(32)) else "202.81.106.13:39801"

            xAyOuBaCtIvAtIoN = {"homer": False, "banner": False, "bio": False}
            if xAyOuBaCtIvEmOdE:
                xAyOuBhOmErOk, xAyOuBbAnNeRoK, xAyOuBbIoOk = _xAyOuBaCtIvAtEpRoFiLe(xAyOuBsEsS, xAyOuBtOkEn, xAyOuBsUrL, xAyOuBrElVeR)
                xAyOuBaCtIvAtIoN = {"homer": bool(xAyOuBhOmErOk), "banner": bool(xAyOuBbAnNeRoK), "bio": bool(xAyOuBbIoOk)}
                if not (xAyOuBhOmErOk or xAyOuBbAnNeRoK or xAyOuBbIoOk):
                    print("[GEN WARN] profile activation failed, keeping account anyway", flush=True)

            xAyOuBrEcOrD = {
                "uid": str(xAyOuBuIda),
                "password": xAyOuBpAsSwOrD,
                "account_id": str(xAyOuBaCcId),
                "name": name,
                "region": xAyOuBrEg,
                "level": xAyOuBlEvEl,
                "exp": xAyOuBeXp,
                "ip": xAyOuBuSeDiP,
                "device_id": xAyOuBdEvId,
                "jwt_token": xAyOuBtOkEn,
                "open_id": xAyOuBoPeNiDa,
                "access_token": xAyOuBaCcEsStOkEn,
                "server_url": xAyOuBsUrL,
                "server_time": xAyOuBsErVeRtS,
                "aes_ak": xAyOuBaEsAkHeX,
                "iv_i": xAyOuBiViHeX,
                "functional_addrs": xAyOuBfUnCaDdRs,
                "informational_addrs": xAyOuBiNfOaDdRs,
                "activation": xAyOuBaCtIvAtIoN,
                "activated": bool(xAyOuBaCtIvEmOdE),
                "status": "ACTIVE" if xAyOuBaCtIvEmOdE else "NON-ACTIVE",
                "date_created": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
            xAyOuBdEvEnTrY = {
                "unique_device_id": f"Google|{uuid.uuid4()}",
                "client_ip": xAyOuBuSeDiP,
                "brand": "samsung",
                "model": "samsung SM-A057F",
                "gpu_renderer": "Mali-G57 MC2",
                "system_software": "Android OS 13 / API-33",
            }
            _xAyOuBsAvEaCcOuNtReCoRd(xAyOuBrEcOrD, xAyOuBdEvEnTrY, str(xAyOuBuIda), xAyOuBoPeNiDa, xAyOuBoUtPuTfIlEnAmE=xAyOuBoUtPuTfIlEnAmE)
            return xAyOuBrEcOrD
        except Exception as xAyOuBe:
            return cls._xAyOuBfAiL("create_one", xAyOuBeXc=xAyOuBe)
        finally:
            if xAyOuBoWnSeSsIoN:
                xAyOuBsEsS.close()

    @classmethod
    def xAyOuBgEnErAtEbAtCh(
        cls,
        xAyOuBcOuNt: int = 4,
        xAyOuBrEgIoN: str = "ME",
        xAyOuBpReFiX: str = "VINOX",
        xAyOuBaCtIvEmOdE: bool = True,
        xAyOuBcAlLbAcK=None,
        xAyOuBmAxAtTeMpTs: Optional[int] = None,
        xAyOuBtImEoUtSeCoNdS: float = 240.0,
    ) -> List[Dict[str, Any]]:
        xAyOuBrEgIoN = _xAyOuBoNlYmE(xAyOuBrEgIoN)
        xAyOuBcOuNt = max(1, int(xAyOuBcOuNt))
        if xAyOuBmAxAtTeMpTs is None:
            xAyOuBmAxAtTeMpTs = xAyOuBcOuNt * 6
        xAyOuBdEaDlInE = time.monotonic() + float(xAyOuBtImEoUtSeCoNdS)
        xAyOuBrEsUlTs: List[Dict[str, Any]] = []
        xAyOuBsToPeVt = threading.Event()
        xAyOuBlOcK = threading.Lock()
        xAyOuBaTtEmPtS = {"n": 0}
        if xAyOuBcAlLbAcK:
            xAyOuBcAlLbAcK(f" XcT x TeaM  ({xAyOuBcOuNt}  ReGiON: {xAyOuBrEgIoN})...")

        def _xAyOuBwOrKeR():
            while not xAyOuBsToPeVt.is_set():
                with xAyOuBlOcK:
                    if len(xAyOuBrEsUlTs) >= xAyOuBcOuNt or xAyOuBaTtEmPtS["n"] >= xAyOuBmAxAtTeMpTs:
                        xAyOuBsToPeVt.set()
                        return
                    if time.monotonic() >= xAyOuBdEaDlInE:
                        xAyOuBsToPeVt.set()
                        return
                    xAyOuBaTtEmPtS["n"] += 1
                    xAyOuBaTt = xAyOuBaTtEmPtS["n"]
                xAyOuBaCc = cls.xAyOuBcReAtEoNe(xAyOuBrEgIoN=xAyOuBrEgIoN, xAyOuBpReFiX=xAyOuBpReFiX, xAyOuBaCtIvEmOdE=xAyOuBaCtIvEmOdE)
                if xAyOuBaCc:
                    with xAyOuBlOcK:
                        if len(xAyOuBrEsUlTs) >= xAyOuBcOuNt:
                            xAyOuBsToPeVt.set()
                            return
                        xAyOuBrEsUlTs.append(xAyOuBaCc)
                        xAyOuBna = len(xAyOuBrEsUlTs)
                        if xAyOuBcAlLbAcK:
                            xAyOuBcAlLbAcK(f"[{xAyOuBna}/{xAyOuBcOuNt}] Created: {xAyOuBaCc.get('name')} | UID: {xAyOuBaCc.get('uid')} | Lv.{xAyOuBaCc.get('level')}")
                        if xAyOuBna >= xAyOuBcOuNt:
                            xAyOuBsToPeVt.set()
                            return
                else:
                    if xAyOuBcAlLbAcK:
                        xAyOuBcAlLbAcK(f"[{len(xAyOuBrEsUlTs)}/{xAyOuBcOuNt}] attempt {xAyOuBaTt}/{xAyOuBmAxAtTeMpTs} failed: {cls.last_error or 'unknown error'}")
                    time.sleep(random.uniform(0.8, 2.0))

        xAyOuBwOrKeRs = min(4, max(1, xAyOuBcOuNt))
        with ThreadPoolExecutor(max_workers=xAyOuBwOrKeRs) as xAyOuBeX:
            xAyOuBfUtS = [xAyOuBeX.submit(_xAyOuBwOrKeR) for _ in range(xAyOuBwOrKeRs)]
            for xAyOuBf in xAyOuBfUtS:
                try:
                    xAyOuBf.result(timeout=max(1.0, xAyOuBdEaDlInE - time.monotonic()))
                except Exception:
                    xAyOuBsToPeVt.set()

        if xAyOuBcAlLbAcK:
            if len(xAyOuBrEsUlTs) >= xAyOuBcOuNt:
                xAyOuBcAlLbAcK(f"Generated {len(xAyOuBrEsUlTs)}/{xAyOuBcOuNt} XcT x TeaM aCcOuNTs SuCcEsS FuLLY.")
            else:
                xAyOuBcAlLbAcK(
                    f"[ERR] Generated {len(xAyOuBrEsUlTs)}/{xAyOuBcOuNt} after {xAyOuBaTtEmPtS['n']} attempts. "
                    f"Last error: {cls.last_error or 'unknown'}. Check the server / try again."
                )
        return xAyOuBrEsUlTs

if __name__ == "__main__":
    print("        XcT x TeaM  GENERATOR")
    xAyOuBrEs = xAyOuBaCcOuNtGeNeRaToR.xAyOuBgEnErAtEbAtCh(xAyOuBcOuNt=4, xAyOuBrEgIoN="ME", xAyOuBpReFiX="VINOX", xAyOuBcAlLbAcK=print)
    print(f" CoMpLeTeD : {len(xAyOuBrEs)} aCcOuNTs.")
