import os
from urllib.parse import parse_qsl, urlencode, urlparse, urlsplit, urlunparse

import validators


def is_url(text: str) -> bool:
    if not isinstance(text, str):
        return False

    return validators.url(text) is True


def is_url_host(url: str | None, hosts: tuple[str, ...]) -> bool:
    return is_url(url) and urlparse(url).hostname in hosts


def is_facebook_url(url: str) -> bool:
    return is_url_host(url, ("www.facebook.com", "facebook.com", "fb.watch"))


def is_instagram_url(url: str) -> bool:
    return is_url_host(url, ("www.instagram.com", "instagram.com"))


def is_linkedin_url(url: str) -> bool:
    return is_url_host(url, ("www.linkedin.com", "linkedin.com", "lnkd.in"))


def is_pinterest_url(url: str) -> bool:
    return is_url_host(url, ("www.pinterest.com", "pin.it"))


def is_soundcloud_url(url: str) -> bool:
    return is_url_host(url, ("soundcloud.com", "on.soundcloud.com"))


def is_spotify_url(url: str) -> bool:
    return is_url_host(url, ("open.spotify.com", "spotify.link"))


def is_tiktok_url(url: str) -> bool:
    return is_url_host(url, ("www.tiktok.com", "tiktok.com", "vt.tiktok.com", "vm.tiktok.com"))


def is_youtube_url(url: str) -> bool:
    return is_url_host(url, ("www.youtube.com", "youtube.com", "youtu.be"))


def is_youtube_music_url(url: str) -> bool:
    return is_url_host(url, ("music.youtube.com"))


def extract_query_params(url: str) -> dict:
    return dict(parse_qsl(urlsplit(url).query))


def extract_file_extension_from_url(url: str) -> str | None:
    if not url:
        return None

    _, extension = os.path.splitext(urlparse(url).path)

    return extension


def strip_query_params(url: str) -> str:
    if not url:
        return ""

    return urlparse(url)._replace(query="", fragment="").geturl()


def remove_query_params(url: str, query_params: list[str]) -> str:
    parsed_url = urlparse(url)

    query_pairs = parse_qsl(parsed_url.query, keep_blank_values=True)
    filtered_pairs = [(name, value) for name, value in query_pairs if name not in query_params]

    new_query = urlencode(filtered_pairs)

    return urlunparse(parsed_url._replace(query=new_query))
