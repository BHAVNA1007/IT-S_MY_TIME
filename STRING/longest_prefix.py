# def longestCommonPrefix(strs):
#     if not strs:
#         return ""
#     prefix = strs[0]
#     for word in strs[1:]:
#         while not word.startswith(prefix):
#             prefix = prefix[:-1]
#             if not prefix:
#                 return ""
#     return prefix


def long(strs):
    if not strs:
        return ""

    pre = strs[0]
    for word in strs[1:]:
        while not word.startswith(pre):
            pre = pre[:-1]
            if not pre:
                return ""
    return pre        