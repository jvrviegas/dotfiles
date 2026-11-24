#!/usr/bin/env bash

# Fjordfire - tmux theme

tmux set-option -gq status on
tmux set-option -gq status-bg "#101A20"
tmux set-option -gq status-fg "#E9AC62"
tmux set-option -gq status-justify left
tmux set-option -gq status-left-length 100
tmux set-option -gq status-right-length 100

tmux set-option -gq message-style "fg=#E9E0CD,bg=#192830,align=centre"
tmux set-option -gq message-command-style "fg=#101A20,bg=#E9AC62,align=centre"

tmux set-option -gq pane-border-style "fg=#243740"
tmux set-option -gq pane-active-border-style "fg=#E9AC62"

tmux set-window-option -gq window-status-activity-style "fg=#E9AC62,bg=#192830,none"
tmux set-window-option -gq window-status-separator ""
tmux set-window-option -gq window-status-style "fg=#E9AC62,bg=#101A20,none"

tmux set-option -gq status-left "#[fg=#E9AC62,bg=#101A20]#[fg=#101A20,bg=#E9AC62,bold] ≡ #[fg=#E9AC62,bg=#101A20] "

tmux set-option -gq status-right "#[fg=#E9AC62,bg=#101A20]#[fg=#101A20,bg=#E9AC62,bold] 󰅐 #[fg=#E9AC62,bg=#243740]#[fg=#E9AC62,bg=#243740] %Y-%m-%d %H:%M #[fg=#243740,bg=#101A20]"

tmux set-window-option -gq window-status-format "#[fg=#9CAFB3,bg=#101A20]#[fg=#101A20,bg=#9CAFB3,bold] #I #[fg=#9CAFB3,bg=#192830]#[fg=#9CAFB3,bg=#192830] #W #[fg=#192830,bg=#101A20]"

tmux set-window-option -gq window-status-current-format "#[fg=#E9AC62,bg=#101A20]#[fg=#101A20,bg=#E9AC62,bold] #I #[fg=#E9AC62,bg=#243740]#[fg=#E9AC62,bg=#243740] #W #[fg=#243740,bg=#101A20]"
