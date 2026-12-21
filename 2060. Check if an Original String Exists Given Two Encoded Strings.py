_OFFSET = 999
_MAX_BIT = 1998
_NEG_MASK = (1 << _OFFSET) - 1
_ZERO_BIT = 1 << _OFFSET
_POS_MASK = _NEG_MASK << (_OFFSET + 1)


def _tokenize(
    s: str,
) -> tuple[list[str | tuple[int, ...]], list[int], list[int]]:
    """Tokenizes an encoded string into letters and digit-run length tuples.

    Each literal letter becomes a 1-character str. Each contiguous digit run
    (1-3 digits from '1'-'9') becomes a strictly ascending tuple of unique
    possible decoded lengths. Also builds suffix [min_len, max_len] arrays.
    """
    tokens: list[str | tuple[int, ...]] = []
    n = len(s)
    idx = 0
    while idx < n:
        ch = s[idx]
        if ch.isdigit():
            d0 = ord(ch) - 48
            end = idx + 1
            if end < n and s[end].isdigit():
                d1 = ord(s[end]) - 48
                end += 1
                if end < n and s[end].isdigit():
                    d2 = ord(s[end]) - 48
                    end += 1
                    l0 = d0 + d1 + d2
                    l1 = d0 + d1 * 10 + d2
                    l2 = d0 * 10 + d1 + d2
                    l3 = d0 * 100 + d1 * 10 + d2
                    if d0 == d1:
                        tokens.append((l0, l1, l3))
                    elif d0 < d1:
                        tokens.append((l0, l2, l1, l3))
                    else:
                        tokens.append((l0, l1, l2, l3))
                else:
                    tokens.append((d0 + d1, d0 * 10 + d1))
            else:
                tokens.append((d0,))
            idx = end
        else:
            tokens.append(ch)
            idx += 1

    t_len = len(tokens)
    suffix_min = [0] * (t_len + 1)
    suffix_max = [0] * (t_len + 1)
    for pos in range(t_len - 1, -1, -1):
        tok = tokens[pos]
        if isinstance(tok, tuple):
            suffix_min[pos] = suffix_min[pos + 1] + tok[0]
            suffix_max[pos] = suffix_max[pos + 1] + tok[-1]
        else:
            suffix_min[pos] = suffix_min[pos + 1] + 1
            suffix_max[pos] = suffix_max[pos + 1] + 1

    return tokens, suffix_min, suffix_max


class Solution:
    """Solves LeetCode 2060 via tokenized 1999-bit rolling mask DP."""

    def possiblyEquals(self, s1: str, s2: str) -> bool:
        """Checks whether s1 and s2 can encode the same original string.

        Pre-parses digit runs into sorted unique-length tuples, rejects
        disjoint length ranges before DP, and sweeps a rolling 1D table of
        1999-bit integers (bit diff + 999 represents wildcard balance diff).
        Applies suffix min/max range masking per cell and advances all
        negative or positive balances together using C bit shifts.

        Args:
            s1: First encoded string of lowercase letters and digits '1'-'9'
                (1 <= len(s1) <= 40, at most 3 consecutive digits).
            s2: Second encoded string of lowercase letters and digits '1'-'9'
                (1 <= len(s2) <= 40, at most 3 consecutive digits).

        Returns:
            True if some original lowercase string can be encoded as both
            s1 and s2, False otherwise.
        """
        if s1.isalpha() and s2.isalpha():
            return s1 == s2

        t1, min1, max1 = _tokenize(s1)
        t2, min2, max2 = _tokenize(s2)
        if max1[0] < min2[0] or max2[0] < min1[0]:
            return False

        t_len1 = len(t1)
        t_len2 = len(t2)
        dp_curr = [0] * (t_len2 + 1)
        dp_curr[0] = _ZERO_BIT

        offset = _OFFSET
        max_bit = _MAX_BIT
        neg_mask = _NEG_MASK
        zero_bit = _ZERO_BIT
        pos_mask = _POS_MASK

        for i in range(t_len1):
            dp_next = [0] * (t_len2 + 1)
            tok1 = t1[i]
            tok1_is_run = isinstance(tok1, tuple)
            min1_i = min1[i]
            max1_i = max1[i]

            for j in range(t_len2 + 1):
                mask = dp_curr[j]
                if not mask:
                    continue
                lo_bit = offset + min2[j] - max1_i
                hi_bit = offset + max2[j] - min1_i
                if lo_bit > hi_bit or hi_bit < 0 or lo_bit > max_bit:
                    continue
                if lo_bit < 0:
                    lo_bit = 0
                if hi_bit > max_bit:
                    hi_bit = max_bit
                mask &= ((1 << (hi_bit - lo_bit + 1)) - 1) << lo_bit
                if not mask:
                    continue

                neg = mask & neg_mask
                if neg:
                    if tok1_is_run:
                        nxt = dp_next[j]
                        for v in tok1:
                            nxt |= neg << v
                        dp_next[j] = nxt
                    else:
                        dp_next[j] |= neg << 1

                if j < t_len2:
                    tok2 = t2[j]
                    tok2_is_run = isinstance(tok2, tuple)
                    pos = mask & pos_mask
                    if pos:
                        if tok2_is_run:
                            nxt = dp_curr[j + 1]
                            for v in tok2:
                                nxt |= pos >> v
                            dp_curr[j + 1] = nxt
                        else:
                            dp_curr[j + 1] |= pos >> 1

                    if mask & zero_bit:
                        if tok1_is_run:
                            nxt = dp_next[j]
                            for v in tok1:
                                nxt |= 1 << (offset + v)
                            dp_next[j] = nxt
                        elif tok2_is_run:
                            nxt = dp_curr[j + 1]
                            for v in tok2:
                                nxt |= 1 << (offset - v)
                            dp_curr[j + 1] = nxt
                        elif tok1 == tok2:
                            dp_next[j + 1] |= zero_bit
                elif (mask & zero_bit) and tok1_is_run:
                    nxt = dp_next[j]
                    for v in tok1:
                        nxt |= 1 << (offset + v)
                    dp_next[j] = nxt

            dp_curr = dp_next

        for j in range(t_len2):
            mask = dp_curr[j] & pos_mask
            if not mask:
                continue
            lo = min2[j]
            if lo > offset:
                continue
            hi = max2[j]
            lo_bit = offset + lo
            hi_bit = offset + (hi if hi < offset else offset)
            mask &= ((1 << (hi_bit - lo_bit + 1)) - 1) << lo_bit
            if not mask:
                continue
            tok2 = t2[j]
            if isinstance(tok2, tuple):
                nxt = dp_curr[j + 1]
                for v in tok2:
                    nxt |= mask >> v
                dp_curr[j + 1] = nxt
            else:
                dp_curr[j + 1] |= mask >> 1

        return bool(dp_curr[t_len2] & zero_bit)