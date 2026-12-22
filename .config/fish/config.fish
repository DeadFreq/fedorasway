# User specific environment
fish_add_path -g "$HOME/.local/bin" "$HOME/bin"
set -gx SHELL "$HOME/.local/bin/fish"

# Include local vendor completions and functions if present
if test -d "$HOME/.local/usr/share/fish/vendor_completions.d"
    if not contains "$HOME/.local/usr/share/fish/vendor_completions.d" $fish_complete_path
        set -a fish_complete_path "$HOME/.local/usr/share/fish/vendor_completions.d"
    end
end

if test -d "$HOME/.local/usr/share/fish/vendor_functions.d"
    if not contains "$HOME/.local/usr/share/fish/vendor_functions.d" $fish_function_path
        set -a fish_function_path "$HOME/.local/usr/share/fish/vendor_functions.d"
    end
end

if status is-interactive
    # Import pywal color sequences (interactive terminals only)
    if test -e "$HOME/.cache/wal/sequences"
        cat "$HOME/.cache/wal/sequences"
    end
end

# opencode
fish_add_path /home/user/.opencode/bin
