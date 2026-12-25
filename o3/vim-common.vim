" The common part of Vim's configuration, the same at home and at work.
"
" Decided in kb/0016-terminal-editor.md. The flakes of the home nixos and
" the work nixos take this file as an input (flake = false) and put it at
" the start of ~/.vimrc; host-local lines may follow it. Every line here is
" listed in o3/customizations.md; change both in the same commit.

" With a ~/.vimrc, Vim does not load defaults.vim, on purpose: its mouse=a
" would take mouse selection away from the terminal (TUIOS). Syntax and
" filetype, which defaults.vim would turn on, are turned on here.
syntax on
filetype plugin indent on

" Copy over OSC 52, forced. Inside a TUIOS pane Vim would prefer the Wayland
" proxy and leave the text on the host. The osc52 package turns on only if
" the terminal's DA1 answer names OSC 52, and TUIOS's does not: force it.
" Pasting over OSC 52 stays off, or p waits for an answer; paste with the
" terminal's own paste (Ctrl+Shift+V). clipmethod accepts osc52 only once
" the package is loaded, hence VimEnter; osc52 alone, because the default
" puts wayland first.
let g:osc52_force_avail = 1
let g:osc52_disable_paste = 1
packadd! osc52
autocmd VimEnter * ++once set clipmethod=osc52
set clipboard=unnamedplus
