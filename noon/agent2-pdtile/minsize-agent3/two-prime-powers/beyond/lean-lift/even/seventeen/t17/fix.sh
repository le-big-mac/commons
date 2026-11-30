fix () 
{ 
    f="$1";
    OLD="$2";
    NEW="$3";
    c=$(grep -cF -- "$OLD" "$f");
    if [ "$c" != "1" ]; then
        echo "NOT UNIQUE ($c): $OLD";
        return;
    fi;
    awk -v old="$OLD" -v new="$NEW" '{ i = index($0, old); if (i) $0 = substr($0, 1, i - 1) new substr($0, i + length(old)); print }' "$f" > "$f.new" && mv "$f.new" "$f";
    echo "done"
}
