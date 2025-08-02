from decman import Directory, Module, File
from pathlib import Path


def homedir(filepath):
    return str(Path.home().joinpath(filepath))


class Dotfiles(Module):
    def files(self) -> dict[str, File]:
        return {
            homedir(".vimrc"): File(source_file="./dotfiles/vimrc"),
            homedir(".bashrc"): File(source_file="./dotfiles/bashrc"),
            homedir(".config/betterlockscreen/betterlockscreenrc"): File("./dotfiles/betterlockscreenrc"),
            homedir(".config/dunst/dunstrc"): File("./dotfiles/dunstrc"),
            homedir(".config/i3/config"): File("./dotfiles/i3"),
            homedir(".config/kitty/kitty.conf"): File("./dotfiles/kitty.conf"),
            homedir(".config/lazygit/config.yml"): File("./dotfiles/lazygit.yml"),
            homedir(".config/picom/picom.conf"): File("./dotfiles/picom.conf"),
            homedir(".config/polybar/config.ini"): File("./dotfiles/polybar.ini"),
            homedir(".profile"): File("./dotfiles/profile"),
            homedir(".config/rofi/config.rasi"): File("./dotfiles/rofi.rasi"),
            homedir(".config/starship.toml"): File("./dotfiles/starship.toml"),
            homedir(".config/waybar/config.jsonc"): File("./dotfiles/waybar.jsonc"),
            homedir(".config/waybar/style.css"): File("./dotfiles/waybar.css"),
            homedir(".config/fish/config.fish"): File("./dotfiles/config.fish"),
            homedir(".config/alacritty/alacritty.toml"): File("./dotfiles/alacritty.toml"),
            homedir(".gitconfig"): File("./dotfiles/gitconfig"),
        }

    def directories(self) -> dict[str, Directory]:
        return {
            homedir(".config/hypr"): Directory(source_directory="./dotfiles/hypr", owner="firesquid"),
            homedir(".config/yazi"): Directory(source_directory="./config/yazi", owner="firesquid"),
            homedir(".config/fish/functions"): Directory(source_directory=".config/functions", owner="firesquid"),
            homedir("wallpapers"): Directory(source_directory="./wallpapers", owner="firesquid"),
        }
